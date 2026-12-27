# Four box arrays off Canada: tools, no whale yet

Ocean Networks Canada has [box arrays](https://wiki.oceannetworks.ca/display/PLATFORM/Hydrophone+Arrays) of four hydrophones, about a metre apart, on the sea floor of the north-east Pacific: at the Barkley node (641 m), on Clayoquot Slope (1,314 m), in Cascadia Basin (2,657 m) and at Endeavour (2,195 m). The build is that of the ADEON landers of our [first pages](../adeon/lander.py), and a heading is noted for each. No page of this project has used them.

Owner @abarsegov, with a Claude Code agent. **No recording has been opened.** This page only shows that the program for the landers works with this build.

`made.py` makes three whales at a time in water of 641 m and looks for them again ([output](made.txt)). Way and distance come back within 2 degrees and 1%. If the clocks of the hydrophones differ, the clicks themselves show it: from every side a click must cross the array with the speed of sound. Made errors of up to 0.3 ms are found to better than a microsecond.

```sh
python3 made.py 1 641 0        # Python 3.11 with numpy, scipy, numba
python3 made.py 3 641 300
```

**What it does not show:** flat water, one kind of click, no other animals and no echoes of the sea floor.
