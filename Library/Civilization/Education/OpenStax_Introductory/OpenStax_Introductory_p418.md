OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 418
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
confidence interval is a random variable. It is the population parameter that is fixed.
If you worked in the marketing department of an entertainment company, you might be interested in the mean number
of songs a consumer downloads a month from Apple Music. If so, you could conduct a survey and calculate the sample
mean, , and the sample standard deviation, s. You would use  to estimate the population mean and s to estimate the
population standard deviation. The sample mean, , is the point estimate for the population mean, μ. The sample
standard deviation, s, is the point estimate for the population standard deviation, σ.
Each of  and s is called a statistic.
A confidence interval is another type of estimate but, instead of being just one number, it is an interval of numbers. It
provides a range of reasonable values in which we expect the population parameter to fall. There is no guarantee that a
given confidence interval does capture the parameter, but there is a predictable probability of success.
Suppose, for the Apple Music example, we do not know the population mean μ, but we do know that the population
standard deviation is σ = 1 and our sample size is 100. Then, by the central limit theorem, the standard deviation for the
sample mean is
The Empirical Rule, which applies to bell-shaped distributions, says that in approximately 95% of the samples, the
sample mean, , will be within two standard deviations of the population mean μ. For our Apple Music example, two
standard deviations is (2)(0.1) = 0.2. The sample mean  is likely to be within 0.2 units of μ.
Because  is within 0.2 units of μ, which is unknown, then μ is likely to be within 0.2 units of  in 95% of the samples. The
population mean μ is contained in an interval whose lower number is calculated by taking the sample mean and
subtracting two standard deviations (2)(0.1) and whose upper number is calculated by taking the sample mean and
adding two standard deviations. In other words, μ is between | and | in 95% of all the samples.
For the Apple Music example, suppose that a sample produced a sample mean | . Then the unknown population
mean μ is between
and
We say that we are 95% confident that the unknown population mean number of songs downloaded from Apple Music
per month is between 1.8 and 2.2. The 95% confidence interval is (1.8, 2.2).
The 95% confidence interval implies two possibilities. Either the interval (1.8, 2.2) contains the true mean μ or our sample
produced an  that is not within 0.2 units of the true mean μ. The first possibility happens for 95% of well-chosen
samples. It is important to remember that the second possibility happens for 5% of samples, even though correct
procedures are followed.
Remember that a confidence interval is created for an unknown population parameter like the population mean, μ.
Confidence intervals for some parameters have the form:
(point estimate – margin of error, point estimate + margin of error)
The margin of error depends on the confidence level or percentage of confidence and the standard error of the mean.
When you read newspapers and journals, some reports will use the phrase "margin of error." Other reports will not use
that phrase, but include a confidence interval as the point estimate plus or minus the margin of error. These are two
ways of expressing the same concept.
NOTE
Although the text only covers symmetrical confidence intervals, there are non-symmetrical confidence intervals (for
example, a confidence interval for the standard deviation).
COLLABORATIVE EXERCISE
Have your instructor record the number of meals each student in your class eats out in a week. Assume that the
