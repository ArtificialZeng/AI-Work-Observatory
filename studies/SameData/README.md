# A ranking moves from 73rd to fourth

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI and work](../../README.md)

**Across 756 comparable occupations, the exposure score for software developers went from 28.80% to 68.94% in two published versions.**

The releases revise a measure applied to the same usage period. The 2.65 million jobs in eight newly above-threshold categories are employment weights. The data cannot measure layoffs.

[Data](revisions.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/SameData/SameData.html) · [SHA256SUMS](SHA256SUMS)

[Text comparison](comma_pairs.csv) · [Employment weights](weighted.json)

[Methods, sources and terms](REPRODUCE.md)

## Check the result

Run from this folder with Python 3.10 or later and assertions enabled.

~~~sh
python3 audit.py
python3 verify_coverage.py
python3 weights.py
python3 commas.py
~~~

Save the HTML file and open it in a browser. Use the language control to switch to Chinese.
