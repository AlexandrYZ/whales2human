# Does adjacency add information at equal elapsed time?

Follow #4403 (4ab62e83c8aacd7aa58a6574f2a788e22f4b0723). Reuse S02 and the published second stamps. No speaker labels. Exploratory prediction conditional on recorded spacing, not a live forecast.

Keep dates with complete clock coverage of S02 rows by ISO date. Require row number and coda number agreement. Drop dates with doubled gaps, year differences, nonsecond resolution or year >=2013. Thin duplicates as #4403, split after 300 s. Any tied second in the closed interval disqualifies a pair. Count all intervening annotations, including untyped ones. Require typed endpoints 3 to 10 seconds apart with zero or one intervening event.

Match one of each within session, start type and exact elapsed seconds, without reuse of candidate pairs. Require prior 30 s counts within two and prior share of start type within 0.20 among typed marks (zero if empty). Greedy by absolute count difference, absolute share difference, then start times. Count days and years before fitting. Stop below 20 days or four years. Report support losses. Endpoint overlap allowed within days.

Otherwise fit ridge logistic (sum loss, L2 coefficient 1, unpenalized intercept) on wait, prior count and share standardized on training data plus start type indicators. Compare adding adjacency. Hold out each year. Require higher repeat proportion for neighbors and >=1% lower Brier averaged equally across dates, positive lower percentile for absolute gain (10,000 date resamples, seed 4403), positive gain omitting each year. Report shared endpoint sensitivity by retaining disjoint matched sets chronologically. No clan search or reply inference. Missing calls, clock rounding and source turnover remain possible.
