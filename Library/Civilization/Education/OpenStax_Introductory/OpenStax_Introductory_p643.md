OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 643
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
• The coefficient of determination is r2 = 0.66312 = 0.4397
• Interpretation of r2 in the context of this example:
• Approximately 44% of the variation (0.4397 is approximately 0.44) in the final-exam grades can be explained by the
variation in the grades on the third exam, using the best-fit regression line.
• Therefore, approximately 56% of the variation (1 – 0.44 = 0.56) in the final exam grades can NOT be explained by the
variation in the grades on the third exam, using the best-fit regression line. (This is seen as the scattering of the
points about the line.)
12.4 Testing the Significance of the Correlation Coefficient
The correlation coefficient, r, tells us about the strength and direction of the linear relationship between x and y.
However, the reliability of the linear model also depends on how many observed data points are in the sample. We need
to look at both the value of the correlation coefficient r and the sample size n, together.
We perform a hypothesis test of the "significance of the correlation coefficient" to decide whether the linear
relationship in the sample data is strong enough to use to model the relationship in the population.
The sample data are used to compute r, the correlation coefficient for the sample. If we had data for the entire
population, we could find the population correlation coefficient. But because we have only sample data, we cannot
calculate the population correlation coefficient. The sample correlation coefficient, r, is our estimate of the unknown
population correlation coefficient.
The symbol for the population correlation coefficient is ρ, the Greek letter "rho."
ρ = population correlation coefficient (unknown)
r = sample correlation coefficient (known; calculated from sample data)
The hypothesis test lets us decide whether the value of the population correlation coefficient ρ is "close to zero" or
"significantly different from zero". We decide this based on the sample correlation coefficient r and the sample size n.
If the test concludes that the correlation coefficient is significantly different from zero, we say that the
correlation coefficient is "significant."
• Conclusion: There is sufficient evidence to conclude that there is a significant linear relationship between x and y
because the correlation coefficient is significantly different from zero.
• What the conclusion means: There is a significant linear relationship between x and y. We can use the regression
line to model the linear relationship between x and y in the population.
If the test concludes that the correlation coefficient is not significantly different from zero (it is close to zero), we
say that correlation coefficient is "not significant".
• Conclusion: "There is insufficient evidence to conclude that there is a significant linear relationship between x and y
because the correlation coefficient is not significantly different from zero."
• What the conclusion means: There is not a significant linear relationship between x and y. Therefore, we CANNOT
use the regression line to model a linear relationship between x and y in the population.
NOTE
• If r is significant and the scatter plot shows a linear trend, the line can be used to predict the value of y for values
of x that are within the domain of observed x values.
• If r is not significant OR if the scatter plot does not show a linear trend, the line should not be used for prediction.
• If r is significant and if the scatter plot shows a linear trend, the line may NOT be appropriate or reliable for
prediction OUTSIDE the domain of observed x values in the data.
PERFORMING THE HYPOTHESIS TEST
• Null Hypothesis: H0: ρ = 0
• Alternate Hypothesis: Ha: ρ ≠ 0
WHAT THE HYPOTHESES MEAN IN WORDS:
• Null Hypothesis H0: The population correlation coefficient IS NOT significantly different from zero. There IS NOT a
significant linear relationship (correlation) between x and y in the population.
• Alternate Hypothesis Ha: The population correlation coefficient IS significantly DIFFERENT FROM zero. There IS A
