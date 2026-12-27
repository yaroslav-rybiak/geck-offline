OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 638
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
where | and | .
The sample means of the x values and the y values are  and , respectively. The best fit line always passes through the
point | .
The slope b can be written as | where sy = the standard deviation of the y values and sx = the standard
deviation of the x values. r is the correlation coefficient, which is discussed in the next section.
Residuals Plots
A residuals plot can be used to help determine if a set of (x, y) data is linearly correlated. For each data point used to
create the correlation line, a residual y - ŷ can be calculated, where y is the observed value of the response variable and ŷ
is the value predicted by the correlation line. The difference between these values is called the residual. A residuals plot
shows the explanatory variable x on the horizontal axis and the residual for that value on the vertical axis. The residuals
plot is often shown together with a scatter plot of the data. While a scatter plot of the data should resemble a straight
line, a residuals plot should appear random, with no pattern and no outliers. It should also show constant error variance,
meaning the residuals should not consistently increase (or decrease) as the explanatory variable x increases.
A residuals plot can be created using StatCrunch or a TI calculator. The plot should appear random. A box plot of the
residuals is also helpful to verify that there are no outliers in the data. By observing the scatter plot of the data, the
residuals plot, and the box plot of residuals, together with the linear correlation coefficient, we can usually determine if it
is reasonable to conclude that the data are linearly correlated.
EXAMPLE:
A shop owner uses a straight-line regression to estimate the number of ice cream cones that would be sold in a day
based on the temperature at noon. The owner has data for a 2-year period and chose nine days at random. A scatter plot
of the data is shown, together with a residuals plot.
Temperature ° F | Ice cream cones sold
70 | 105
85 | 240
65 | 49
72 | 147
80 | 231
61 | 38
75 | 193
78 | 196
68 | 89
Table 12.5 Table showing the number of ice
cream cones sold on nine random days and
the temperature at noon on those days.
