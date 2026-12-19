from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
import rasterio
from rasterio.windows import Window
from rasterio.warp import transform

folder = Path(__file__).resolve().parent
labels = pd.read_csv(folder / "county_year_labels.csv")
sites = pd.read_csv(folder / "sentinel_sources.csv")
sites["year"] = sites.date.str[:4].astype(int)
cache = folder / "cache"
cache.mkdir(exist_ok=True)

def read(url, point, size):
    with rasterio.open(url) as src:
        x, y = transform("EPSG:4326", src.crs, [point.lon], [point.lat])
        row, col = src.index(x[0], y[0])
        if size == 128:
            row, col = row // 2 * 2, col // 2 * 2
        window = Window(col-size//2, row-size//2, size, size)
        return src.read(window=window, boundless=True, fill_value=0), src.window_transform(window), src.crs

def load(point):
    path = cache / f"{point.site_id}_{point.year}.npy"
    if path.exists():
        return np.load(path, allow_pickle=False)
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MAX_RETRY=3, GDAL_HTTP_TIMEOUT=60):
        scl, sa, sc = read(point.scl_url, point, 64)
        rgb, ra, rc = read(point.visual_url, point, 128)
    assert sc == rc and sa.almost_equals(ra * ra.scale(2, 2))
    clear = np.isin(scl[0], [4, 5, 6]).repeat(2, 0).repeat(2, 1)
    clear &= np.any(rgb > 0, axis=0)
    assert np.isclose(clear.mean(), point.clear_fraction)
    rgb[:, ~clear] = 0
    np.save(path, rgb)
    return rgb

if __name__ == "__main__":
    pairs = labels.merge(sites, on=["county", "year"], validate="one_to_many", how="left")
    assert len(labels) == 188 and len(pairs) == 376
    assert pairs.groupby(["county", "year"]).site_id.nunique().eq(2).all()
    with ThreadPoolExecutor(4) as pool:
        images = np.stack(list(pool.map(load, pairs.itertuples())))
    target = folder.parent / "Kenya_2019_2022.npz"
    np.savez_compressed(target, X=images.reshape(188, 2, 3, 128, 128),
                        y=labels.poverty_rate.to_numpy("float32"),
                        county=labels.county.to_numpy(str), year=labels.year.to_numpy())
    print("Saved", target)
