OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 648
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
b. The x values in the data are between 65 and 75. Ninety is outside of the domain of the observed x values in the data
(independent variable), so you cannot reliably predict the final exam score for this student. (Even though it is possible to
enter 90 into the equation for x and calculate a corresponding y value, the y value that you get will not be reliable.)
To understand really how unreliable the prediction can be outside of the observed x values observed in the data, make
the substitution x = 90 into the equation.
The final-exam score is predicted to be 261.19. The largest the final-exam score can be is 200.
NOTE
The process of predicting inside of the observed x values observed in the data is called interpolation. The process of
predicting outside of the observed x values observed in the data is called extrapolation.
TRY IT 12.11
Data are collected on the relationship between the number of hours per week practicing a musical instrument and
scores on a math test. The line of best fit is as follows:
ŷ = 72.5 + 2.8x
What would you predict the score on a math test would be for a student who practices a musical instrument for five
hours a week?
12.6 Outliers
In some data sets, there are values (observed data points) called outliers. Outliers are observed data points that are
far from the least squares line. They have large "errors", where the "error" or residual is the vertical distance from the
line to the point.
Outliers need to be examined closely. Sometimes, for some reason or another, they should not be included in the
analysis of the data. It is possible that an outlier is a result of erroneous data. Other times, an outlier may hold valuable
information about the population under study and should remain included in the data. The key is to examine carefully
what causes a data point to be an outlier.
Besides outliers, a sample may contain one or a few points that are called influential points. Influential points are
observed data points that are far from the other observed data points in the horizontal direction. These points may have
a big effect on the slope of the regression line. To begin to identify an influential point, you can remove it from the data
set and see if the slope of the regression line is changed significantly.
Computers and many calculators can be used to identify outliers from the data. Computer output for regression analysis
will often identify both outliers and influential points so that you can examine them.
Identifying Outliers
We could guess at outliers by looking at a graph of the scatterplot and best fit-line. However, we would like some
guideline as to how far away a point needs to be in order to be considered an outlier. As a rough rule of thumb, we can
flag any point that is located further than two standard deviations above or below the best-fit line as an outlier.
The standard deviation used is the standard deviation of the residuals or errors.
We can do this visually in the scatter plot by drawing an extra pair of lines that are two standard deviations above and
below the best-fit line. Any data points that are outside this extra pair of lines are flagged as potential outliers. Or we can
do this numerically by calculating each residual and comparing it to twice the standard deviation. On the TI-83, 83+, or
84+, the graphical approach is easier. The graphical procedure is shown first, followed by the numerical calculations. You
would generally need to use only one of these methods.
