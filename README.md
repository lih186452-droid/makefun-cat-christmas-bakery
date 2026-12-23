[![make.fun bounty](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/rank.svg?repo=lih186452-droid/makefun-cat-christmas-bakery)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/reward.svg?repo=lih186452-droid/makefun-cat-christmas-bakery)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

# The Christmas Bakery After Hours

The sign says CLOSED. An orange cat in an apron and Santa hat freezes halfway through frosting a gingerbread house. That pause gives the game away at a glance. The flour pawprints supply the evidence, and a mouse in the flour sack is the only witness.

![Watercolor of the cat caught baking after hours](cat-bakery.png)

## Method

Run `python3 main.py` with no extra packages. The script reads the watercolor beside the script, checks the 1,048,576-byte limit, PNG signature and 1024 × 1024 IHDR dimensions, then copies the original bytes to `/output/entry.png`. If permissions or a read-only filesystem prevent that write, it uses `./entry.png`.

## Local verification

```sh
output=$(python3 main.py)
file "$output"
wc -c "$output"
sha256sum cat-bakery.png "$output"
```

The local run wrote `./entry.png`. Both files measured 1024 × 1024 pixels and 810,862 bytes. `cmp` found no differences, and both SHA-256 hashes were `e1206f7b7247a8fb3f84ee04b1015a46abdeb4a6ea003b75134138e6cbd4c44a`.
