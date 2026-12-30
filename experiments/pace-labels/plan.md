
## Before scoring, implementation note · T-5128

The no-Blake condition refers to the complete refit without BLE.
Also report the original predictions with those rows removed. All
sensitivity screens apply before constructing either target or history
sets. For the doubled-click check separately remove just the flagged
Virginia rows (VAC2018-510 and VAC2019-510 with interval ≥1.4 and low
≥0.9). The wider equipment check still excludes every VAC recording.
For recording noise, rerun requiring deployment files' published noise
within 3 dB of the target’s for each history track (half power to
double). A missing value cannot qualify. These checks have no vote.
Centring, where used for reproduction, uses exact integer UTC differences
as in the [parent recount](../own-other-adeon/second.py).
All reported additional gains are differences of the same squared losses,
including the shifted term against recent O+M. Pool the fixed predictions
by date across recorders, and across all views of a day in the bootstrap.
