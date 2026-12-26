# Results

The model comparison table reports the original project results, independently verified using the supplied CSV and an equivalent NumPy QR-based ordinary least squares calculation. More precise AIC, BIC, PRESS and PRESS/n values are from the verification calculation; values agree with the original report to its displayed rounding precision. The dataset summary counts are from the supplied CSV and documented filters.

MSE here is residual sum of squares divided by n (in-sample, years squared). PRESS is the sum of squared leave-one-row-out prediction errors for the fitted specification; PRESS/n is a mean squared prediction residual. The original final model also reports residual variance (RSS/(n-p)) of approximately 6.707767. These are not independent country-level or future-year test scores.

The original implementation of Mallows' Cp uses each model's own RSS/n as its reference variance, reducing to 2p. Those numbers are deliberately not presented as a valid independent model-selection criterion.
