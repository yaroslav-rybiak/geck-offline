OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 651
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
x | y | ŷ | y – ŷ
71 | 159 | 169 | 159 – 169 = –10
69 | 151 | 160 | 151 – 160 = –9
69 | 159 | 160 | 159 – 160 = –1
Table 12.6
We are looking for all data points for which the residual is greater than 2s = 2(16.4) = 32.8 or less than –32.8. Compare
these values to the residuals in column four of the table. The only such data point is the student who had a grade of 65
on the third exam and 175 on the final exam; the residual for this student is 35.
How does the outlier affect the best fit line?
Numerically and graphically, we have identified the point (65, 175) as an outlier. We should re-examine the data for this
point to see if there are any problems with the data. If there is an error, we should fix the error if possible, or delete the
data. If the data is correct, we would leave it in the data set. For this problem, we will suppose that we examined the data
and found that this outlier data was an error. Therefore we will continue on and delete the outlier, so that we can explore
how it affects the results, as a learning experience.
Compute a new best-fit line and correlation coefficient using the ten remaining points:
On the TI-83, TI-83+, TI-84+ calculators, delete the outlier from L1 and L2. Using the LinRegTTest, the new line of best fit
and the correlation coefficient are:
ŷ = –355.19 + 7.39x and r = 0.9121
The new line with r = 0.9121 is a stronger correlation than the original (r = 0.6631) because r = 0.9121 is closer to one.
This means that the new line is a better fit to the ten remaining data values. The line can better predict the final exam
score given the third exam score.
Numerical Identification of Outliers: Calculating s and Finding Outliers Manually
If you do not have the function LinRegTTest, then you can calculate the outlier in the first example by doing the
following.
First, square each |y – ŷ|
The squares are 352; 172; 162; 62; 192; 92; 32; 12; 102; 92; 12
Then, add (sum) all the |y – ŷ| squared terms using the formula
(Recall that yi – ŷi = εi.)
= 352 + 172 + 162 + 62 + 192 + 92 + 32 + 12 + 102 + 92 + 12
= 2440 = SSE. The result, SSE is the Sum of Squared Errors.
Next, calculate s, the standard deviation of all the y – ŷ = ε values where n = the total number of data points.
The calculation is | .
For the third exam/final exam problem, | .
Next, multiply s by 2:
(2)(16.47) = 32.94
32.94 is 2 standard deviations away from the mean of the y – ŷ values.
If we were to measure the vertical distance from any data point to the corresponding point on the line of best fit and
that distance is at least 2s, then we would consider the data point to be "too far" from the line of best fit. We call that
point a potential outlier.
For the example, if any of the |y – ŷ| values are at least 32.94, the corresponding (x, y) data point is a potential outlier.
