# Compare two groups in 3D

The rings represent the ten columns. Each dot is player 9j+x, where j is its ring and x is its position on that ring. The animation shows the groups at shifts zero and one in the first and second rounds. Their only shared player is 81, shown in indigo. Successive shifts wrap around the rings. The full group in each round occupies its dashed column.

[Animated guide](guide.gif) · [Offline viewer](explore.html). Save the HTML and open it in a browser to choose any groups from different rounds. The viewer uses the literal schedule and runs offline. To regenerate both files with Python and Pillow, run the command below with an installed TrueType font.

~~~sh
python3 figures/make_guide.py --font /path/to/font.ttf
~~~
