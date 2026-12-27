OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 637
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
X (depth in feet) | Y (maximum dive time)
90 | 25
100 | 22
Table 12.4
The third exam score, x, is the independent variable and the final exam score, y, is the dependent variable. We will plot a
regression line that best "fits" the data. If each of you were to fit a line "by eye," you would draw different lines. We can
use what is called a least-squares regression line to obtain the best fit line.
Consider the following diagram. Each point of data is of the the form (x, y) and each point of the line of best fit using
least-squares linear regression has the form (x, ŷ).
The ŷ is read "y hat" and is the estimated value of y. It is the value of y obtained using the regression line. It is not
generally equal to y from data.
Figure 12.10
The term y0 – ŷ0 = ε0 is called the "error" or residual. It is not an error in the sense of a mistake. The absolute value of
a residual measures the vertical distance between the actual value of y and the estimated value of y. In other words, it
measures the vertical distance between the actual data point and the predicted point on the line.
If the observed data point lies above the line, the residual is positive, and the line underestimates the actual data value
for y. If the observed data point lies below the line, the residual is negative, and the line overestimates that actual data
value for y.
In the diagram in Figure 12.10, y0 – ŷ0 = ε0 is the residual for the point shown. Here the point lies above the line and the
residual is positive.
ε = the Greek letter epsilon
For each data point, you can calculate the residuals or errors, yi - ŷi = εi for i = 1, 2, 3, ..., 11.
Each |ε| is a vertical distance.
For the example about the third exam scores and the final exam scores for the 11 statistics students, there are 11 data
points. Therefore, there are 11 ε values. If you square each ε and add, you get
This is called the Sum of Squared Errors (SSE).
Using calculus, you can determine the values of a and b that make the SSE a minimum. When you make the SSE a
minimum, you have determined the points that are on the line of best fit. It turns out that the line of best fit has the
equation:
