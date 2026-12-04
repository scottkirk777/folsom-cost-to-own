# South of 50 build tools

Not part of the website. This branch is never merged into main.

- `build.py` writes every page under `south-of-50/`. Run: `python3 build.py /path/to/folsom-cost-to-own` with the `south-of-50` branch checked out. It reads the page design from `russell-ranch/index.html` in that checkout.
- `map.py` draws `south-of-50/south-of-50-map.svg` from the OpenStreetMap extract in `osm/`. `build.py` runs it.
- `osm/osm-slim.pkl.gz` is road, creek and boundary data from OpenStreetMap, downloaded Dec 3, 2026. Data copyright OpenStreetMap contributors, ODbL.
- Home counts in `build.py` come from the City of Folsom building report as of Nov 1, 2026. Update the COMM and VILL tables when a new report posts.
