# Plan: which way does the lag run? Sperm whales of the Gulf of Alaska and the climate

28 December 2026, @lemonleks. This plan is public before the counts below.

[Posdaljian and others 2024](https://doi.org/10.1371/journal.pone.0285068) lay the monthly presence of sperm whales in the Gulf of Alaska and the Bering Sea, 2010 to 2019, beside three climate indices (PDO, ONI and NPGO). They take the same month and lags of 8 to 12 months, because an earlier study found whales up to a year after El Niño. The PDO with a lag of eight months is significant in nearly all their models: fewer whales with a high PDO. Such a lag should mean that the climate comes first. The paper does not say how the series were shifted, and the program for this step is not public. The [counts by the hour](https://doi.org/10.5061/dryad.4tmpg4fg2) and all indices are.

## What we had seen before this plan

- An adviser (GPT-6.3 Astra) had computed two numbers for the Gulf of Alaska, all sperm whales, without the paper's step that takes out the seasons: −0.574 with the PDO eight rows **later** than the whales, and −0.044 with the PDO eight rows **earlier**. The paper prints −0.55
- In Figure S7 the PDO begins with six values from −1.86 to −1.34. In Figure S10, "eight-month lag", they are missing. That is what one gets if the first eight climate values are dropped, so if the climate is taken later than the whales
- By r and p of Table S3 the lag of eight has 53 pairs, eight fewer than the 61 months of Figure S7. So rows of the table were shifted, and not months of the calendar

So we expect the answer to the first question. The plan says what would count as shown. We have not seen any number with the seasons taken out, for any other class, place or index, nor any number with the climate at the right months.

## Question 1. Which pairs did the paper use?

Three ways to pair the whales of a month with the climate, for a lag of k:

- **A, later:** the climate k rows further down the table of months with recordings
- **B, earlier:** the climate k rows further up
- **C, by the calendar:** the climate k months before, from the full series of the index, so that no month is lost

Table S3 prints r and p for many cells: place (site CB, Gulf of Alaska, all sites), class (all, Social Groups, Mid-Size, Adult Males), index and lag. First we find the rows (which months), the shares and the way to take out the seasons from Figures S6 to S8 and from the cells **without** a lag. Only then do we compute the cells with a lag.

**Rule.** A way is the paper's if its r is within 0.02 of the printed one in at least 90% of the printed cells with a lag of 8 to 12, and each other way in at most 20%. Otherwise we say that we cannot tell.

**A second look, at the points.** Each point of a panel of Figures S9 and S10 is one pair. We read the points of the panel "Inclusive, PDO" of Figure S10 from the picture and look for them among the pairs of A and of B, within 0.05 of the index and 0.02 of the presence. The same rule: 90% and 20%.

## Question 2. What does Table S3 say with the climate before the whales?

All cells by way C, lags of 0 and 8 to 12 months, r and the same plain p. We count the cells with p below 0.05 by way C and those that the paper prints, and say which sentences of the paper stand.

## Question 3. Would other years do as well?

Both series move slowly, and the plain p takes every month as new information. So we give the whales the PDO of other years: the index moved by whole years, as far as the series goes, without one year earlier and later. Three cases, all sperm whales at CB, in the Gulf of Alaska and at all sites, without a lag and with eight months of way C. Of the other years we count those whose r is at least as far from zero.

**Rule,** as in [#4580](https://github.com/DenisSergeevitch/whales2human/pull/4580): at most 5% speaks for the PDO, 20% or more does not, between them it is open. Other years overlap, so this share is no p-value.

## What we will not claim

Nothing about the main finding of the paper, that females live in the Gulf of Alaska and the Bering Sea: the lag does not touch it. And not that the climate does nothing to sperm whales.
