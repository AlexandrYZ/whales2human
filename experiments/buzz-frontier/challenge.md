# Could a partial move help?

27 December 2026, after seeing the [first score](output.txt). Both wins over
E came with B already moving in the direction of X. A full move might
overshoot. On the same nominal primary cases compute, separately for E
and the trend, the best possible *single* weight w in [0,1] in hindsight
on the segment from that forecast to X. Minimize equal-date mean absolute
error. Check endpoints and all casewise zero-error breakpoints inside the
interval, choosing the smallest minimizer. Repeat without each date.
This is a ceiling for one shared adjustment on these rows. It cannot
establish a gain on new data or rescue the frozen forecast.
