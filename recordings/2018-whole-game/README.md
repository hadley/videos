# Whole game

Hi. In this data analysis, I'm going to do a quick run-through of a fairly realistic analysis of a dataset that I found on the web about some building permits. It's a little bit unauthentic because I've worked through it a couple of times to make sure I can show you some interesting things, but you're going to see everything I'm doing as I work through this data analysis.

I'm going to work in an R Markdown document, and I'm going to start off with the title, and I'm going to start by loading the tidyverse, which is the suite of R packages that we're going to use to do all the data analysis.

![The editor contains the heading “US building permit” and an empty setup code chunk.](images/00030.jpg)

Starting an R Markdown document.

## Reading building permit data

The first thing you always have to do in a data analysis is load the data. I have this copied already, and this came from Texas A&M's Real Estate Research Center. I'll load that.

![The setup chunk runs library(tidyverse), displaying the attached packages and conflicts. A Data import section has been added below.](images/00042.jpg)

Loading the tidyverse.

As I work through this analysis, I'm going to write code, but I'm also going to write some text that's going to remind me where these things have come from. I'm going to load this in, and I'm going to call this `permits_raw`, and this is a CSV file. I'm going to load that in, and then I'm going to print it to see what's going on.

![The document links to the Texas A&M building permits page. A new code chunk starts a read_csv() call, with the filename not yet entered.](images/00070.jpg)

Documenting the data source and beginning the import.

When we read this in, readr, the package that powers this, is going to tell us all of the column types, and then I printed it out to see what's going on. The first thing I need to fix here is this null value. In R, we use `NA` for missing value. I'm going to tell `read_csv()` what to do.

![The printed table shows Abilene, Texas, records with literal null entries in change columns. The console lists the inferred column types, including character types for date and those change columns.](images/00091.jpg)

Inspecting the imported permits data.

Let's rerun that and reprint it out, and now you can see we've got this specially formatted `NA`, which is short for not applicable or missing. To quickly explain the data, the area is a metropolitan standard area, which is how the census divides up the country into big cities. We've got the date, which is month/year. That's currently stored as a character vector or strings, which is going to make it hard to plot, so we'll fix that shortly.

![The read_csv() call treats "null" as missing. The printed table shows NA values, while date entries such as 01/1980 are typed as character strings.](images/00120.jpg)

Imported building-permit data in RStudio.

Then we've got F1, that's one-family house. We've got F2–4, that's a house with two to four families in it. And we've got also, if we scroll across, F5, which is a five-plus-family house. Then we have the units, which is number of buildings. We have the change in units. Then we've got the value, which is the average value of building, and then the value change, which is the change in the value.

![The table is scrolled to the F2–4 and F5 fields, showing units, values and changes. Notes below define the housing categories and measurements.](images/00182.jpg)

Additional permit-data columns.

## Tidying dates and selecting columns

You'll see the data goes back quite a long time, so I'm going to start off by looking at the last 10 years of data. I'm going to create a new data frame called `permits`. If I want to filter by year, I need a year variable first.

![A new code chunk contains an unfinished assignment to permits. The displayed data includes dates from 1980, and the notes describe date as month/year.](images/00199.jpg)

Starting a new permits data frame.

I'm going to use this function called `separate()`, which is going to split date into month and year. How do I want to split it up? I want to split it breaking up on this slash character. Then because month and year are integers, I'm going to ask `separate()` to split them up.

![The code being written pipes the raw data into separate(), naming month and year as the output columns and using a slash as the separator. No result is shown yet.](images/00220.jpg)

Separating the date column.

We get an error because of a spelling mistake. `permits_raw`, rerun that code and rerun this and see what happens. We get month and year. That looks good.

![The separate() call splits date at the slash into month and year. An earlier output reports that permits_raw was not found; permits_raw now appears in the environment.](images/00237.jpg)

Correcting the dataset name in RStudio

Now I want the last 10 years of data. I'm going to say the year should be greater than 2007. And the one other thing I want to do here is there's a bunch of these change variables. I don't think it's a bad idea to distrust any computation that someone else has done. Maybe they've done it correctly, but you always want to verify that, and we can do that pretty easily ourselves.

![The pipeline filters for year greater than 2007. The displayed result has 44,707 rows and 15 columns, including several change variables.](images/00259.jpg)

Filtering permits to recent years

I'm going to get rid of all of the variables that end with change. Now we've got about 44,000 rows and about nine columns.

![The select() call uses end_with("change"), and R reports that it could not find the function end_with.](images/00281.jpg)

Attempting to remove change variables

## Exploring permits over time

Now that I've got the data in a very basic shape, I'm going to do some very basic EDA to get a sense of what's going on with this dataset. A useful tool for that is a count. I'm going to say count by year, and again, it's pretty common in a data analysis, so I've got to assign that to a variable.

![The cleaned output above has 44,707 rows and nine columns. A count(year) call fails because the object permits has not been found.](images/00310.jpg)

Starting exploratory counts by year

You can see we've got about 45,000 records per year, maybe a little less in 2015 and 2016, 2017. I could also break it down by area, and you can see most of them have 119 observations.

![The table shows 4,560 records annually from 2008 through 2013, 4,572 in 2014, 4,380 in 2015 and 2016, and 4,015 in 2017.](images/00334.jpg)

Counting records by year in RStudio.

I'm going to use a pretty useful little trick here. I'm going to do a double count. I'm going to say now count how many had that count of area. You can see that there was one area that had 47 records, 16 areas that had 84, and 364 that had all 119 records. It's useful to give me a little idea of what's going on.

![The code counts records by area, then counts those totals: one area has 47 records, 16 have 84, and 364 have 119.](images/00356.jpg)

Counting areas by their number of records.

For this analysis, I'm going to focus on single-family homes, and I think it's a good idea to start with a quick visualization of that. I want a time series, so I want time on the x-axis. Let's fix that now. I need a new variable.

![Below a note about focusing on single-family homes, an initial ggplot call uses year plus month divided by 12. No plot is shown yet.](images/00380.jpg)

Starting a time-series plot for single-family homes.

I'm going to recreate date very quickly in lubridate. I'm going to take month minus 1 and divide it by 12 and add that onto year. January of 2007 will be 2007, February will be 2007 plus a little bit. I want date on the x-axis. I want to put the number of single-family dwellings on the y-axis, and it's always a good idea to start out with points.

![A mutate call adds date as year plus (month minus 1) divided by 12. The unfinished ggplot call below still uses year plus month divided by 12.](images/00406.jpg)

Creating a numeric date variable.

I get an error because I didn't spell the name correctly. Let's turn this into a plot, which is not very useful because most of the data is in this big black blob down at the bottom. Let's turn this into lines, which is also not very useful because we get one line. I need to tell it how to break it up into lines. I need to tell it how it's grouped, and it's grouped by area.

![Most points form a dense black band near zero, with scattered observations reaching above 3,000. The console shows an initial misspelling error followed by the corrected plot command.](images/00425.jpg)

Scatterplot of single-family units over time.

![The code groups lines by area. A few lines stand out at higher values, but most overlap in a dense band near the bottom.](images/00450.jpg)

Line plot grouped by area.

This helps a little bit. We can see a few of the bigger cities, but most of the data is this big black blob down here at the bottom again. Let's weed things down a bit. Let's focus on a smaller subset, and let's focus on big cities.

It's possible that this is going to bias our results because maybe big cities are different to small cities in some way. But even taking that into account, I think it's a good place to start with the places you've got the most data. If this was a real data analysis, you'd later come on and extend those same ideas and look at all of the cities and not just the big ones.

![Below the crowded line plot, the presenter adds a Focus section noting that selecting big cities could bias the results.](images/00487.jpg)

A note proposes focusing on big cities.

## Focusing on larger cities

Let's start by figuring out which are the big cities. We want to summarize `permits`. I want to group it by area, and then I'm going to compute the average number of single-family dwellings built each month. I want to see the ones that are the biggest, so I'll arrange that in descending order.

![The pipeline now uses `summarise(mean = mean(f1units))` after grouping by area.](images/00513.jpg)

Calculating average permits by area.

![A table lists areas and their mean permit counts, with 381 rows in total. The presenter has begun adding an `arrange()` step; the displayed table is not yet sorted by descending mean.](images/00519.jpg)

Viewing the area-level averages.

Houston's right there at the top: 2,500 new building permits for single-dwelling homes every month, then Dallas, Atlanta, Phoenix, Washington, Austin, and so on. I want to save this to a variable, `F1_units`, and then I'm going to look at all of the cities that have greater than 100 every month. That gives us about 100 rows.

![The code saves the area averages in descending order to `f1units`, then filters for a mean greater than 100. No filtered table is visible yet.](images/00560.jpg)

Filtering for higher-volume cities.

This gives us 100 cities, and now we need to go back and find all the permits for those cities. I'm going to do that with a `semi_join()`. This is going to say give me all of this permits data that matches these cities that I've picked out. Let's print that out again.

![In RStudio, the speaker begins writing a semi_join to select permit records. The preceding summary table ranks Houston first, followed by Dallas and Atlanta.](images/00581.jpg)

Selecting larger cities for a semi-join.

I'm going through all of these functions really quickly. You're not going to know what most of them do, but that's fine. You'll learn what they do over the course of the semester. But for now, focus on this process. I try out something, I look at the result, and then see how that's going.

![The completed semi_join matches areas with a mean above 100. The printed result contains 11,424 rows, with the first rows showing monthly records for Albuquerque.](images/00603.jpg)

Inspecting the filtered permit data.

I've now got 11,000 rows, and let's go up and redo this plot. Now instead of all of the permits data, I'm going to look at the permits data for the bigger cities. That makes things a little better. We've got rid of a bunch of these little cities down the bottom. It's still pretty hard to see what's going on.

![A few city series rise above 3,000 permits, while many overlapping lines form a dense band near the bottom, making individual trends difficult to distinguish.](images/00627.jpg)

Line plot for the selected cities.

One quick trick I can do is make the lines transparent. I can add some alpha transparency. Makes things a little better. Now we can't see the big cities, but we can see what's going on in the smaller cities, and of course, it should be using `big` here. Helps a little bit.

![The corrected plot uses permits_big. Many overlapping lines form a dark band at lower permit counts, while the highest-count cities appear as faint individual lines.](images/00657.jpg)

Transparent lines for the bigger cities.

Another thing that's sometimes helpful is maybe I could try doing a `log10` transformation. A log transformation is often useful when you've got data that spans multiple orders of magnitude. We've got these really big cities like Houston as well as much, much smaller cities. Let's try that. That seems to do quite a good job of shrinking the biggest cities down and expanding the smaller cities up.

![Adding scale_y_log10() spreads the lower-count cities vertically and compresses the highest counts. Repeated rises and dips across the city lines are more visible.](images/00675.jpg)

Plotting permit counts on a log scale.

Now it looks like we can see that maybe there's some kind of common pattern going on within a year, and then maybe there's some sort of common long-term trends. One easy way to make those long-term trends a little easier to see is to add on a smooth line. Let's do that. See what happens.

This is interesting. We can start to see maybe that there's some sort of long-term structural things that are affecting many cities. But it's still a little hard to see because we've got these two problems: we've got this strong pattern within the year, and the cities are still spread out. Can we do better?

![A blue smooth line falls early, fluctuates around 2010–2012, then rises gradually through 2017. The individual city lines remain widely spread and show repeated sharp fluctuations.](images/00717.jpg)

A smooth trend over the city lines.

## Seasonal patterns in Houston

To do that, we're going to use a model because models are really powerful tools for partitioning the signal. We're going to try and partition this pattern, this signal, into this monthly component and then what's left, maybe this smoother long-term trend. It's going to be easiest to do that if I start by focusing on just one city.

![Many gray city lines fluctuate sharply and span a wide range. A blue smoothed line dips around 2009–2011, then rises gradually.](images/00743.jpg)

Building permits across cities over time.

I'm going to find the city, and I can't remember exactly what the name of Houston's metropolitan statistical area is, and it's quite long, so I'm going to use a little string, a regular expression function, to look for all of the areas that contain the word Houston. I want to check that worked. That looks good. They've got 119 records about Houston, The Woodlands, and Sugar Land.

![R code filters permit records for area names containing “Houston” and saves them in a new object called houston.](images/00765.jpg)

Selecting the Houston area.

Now I'm going to redraw that plot with this one city. With this one city, you can see it looks like there's a pretty strong seasonal trend. We could maybe pull that out even more by putting month on the x-axis and drawing a separate line for each year. Then since we found the `log10` scale useful before, let's try it again here.

![A count of the filtered data shows 119 records for Houston–The Woodlands–Sugar Land, TX. Code for a line plot is being edited below the earlier multi-city chart.](images/00786.jpg)

Checking the Houston selection.

I think there's some sort of evidence of a strong seasonal pattern here. You can see there's more building permits earlier in the year than in winter.

This raises a whole bunch of questions in my head, and I'm jotting them down. I'm not going to solve them right now, but is this pattern the same everywhere? What drives it? Is it the weather?

![Lines for individual years generally rise toward spring and fall later in the year, though the patterns vary.](images/00829.jpg)

Houston building permits by month and year.

Maybe it's the weather because fewer houses are built in winter, but why is that? Because Houston in July is less pleasant than Houston in December. It's a little weird to see this pattern in Houston where anything to do with the weather is nicer in winter than it is in summer.

![Below the plot, notes ask whether the pattern is universal and whether weather drives it. A note comparing Houston in July and December is being typed.](images/00855.jpg)

Questions about the seasonal pattern.

But let's try and extract that pattern out. We're going to do this by using a linear model. In this class, we're going to use a little package called modelr, which helps us out with a few things.

![A new code chunk runs `library(modelr)` beneath the plot and questions about seasonality.](images/00875.jpg)

Loading modelr in RStudio.

I'm going to create a model of Houston, and what I'm going to try and do is predict the number of units based on the month. I'm going to treat that month as a categorical variable rather than a continuous value. I don't believe this model is a good model. I know there's other stuff going on here. I'm using it as a way to partition the signal into this monthly effect and what's left.

![The code creates `houston_mod` with `lm(log(f1units) ~ factor(month), data = houston)`, treating month as a categorical predictor of log units.](images/00895.jpg)

Fitting a monthly model for Houston.

First of all, I can look at what this model captures. I'm going to use this `add_predictions` function. That's going to add a column of predictions to my data frame. It's called `add_predictions`, and if we scroll across, you'll see this new column called `pred`.

![The code pipes Houston data into add_predictions(houston_mod). The table shows the first five of 11 columns; the pred column is not yet visible.](images/00924.jpg)

Adding model predictions to the Houston data.

I'm going to plot this. I'm going to plot the date on the x-axis, the predicted values on the y-axis, and then draw that with a line. You can see what this model has captured is this repeating seasonal pattern.

![The full plot shows the same yearly shape repeating from roughly 2008 to 2018, with predictions ranging from about 7.6 to 7.95.](images/00945.jpg)

The monthly prediction pattern over time.

What might be more useful is to look at the residuals from the model: rather than that monthly signal, what remains after we remove that monthly signal. I'm going to use exactly the same code, but instead of adding predictions, I'm going to add residuals, and that variable is called `resid`.

![A second pipeline now calls add_residuals(houston_mod), but its plot mapping still uses pred. The displayed chart remains the earlier predictions plot.](images/00964.jpg)

Switching from predictions to residuals.

This is, I think, quite interesting and quite useful because now that we've removed that strong monthly pattern, we can see the longer-term trends much more clearly. We can see there's this big jump around 2010 and a steady increase and then maybe a slight decrease. We could certainly think more about that, like what's driving this trend, what happened around 2010. Lots of good questions that we could continue on with.

![The residuals fall sharply before 2010, then generally rise from a low around 2011 to a peak around 2015, followed by fluctuations.](images/00996.jpg)

Houston model residuals over time.

## Modeling all metropolitan areas

But what I'm going to do next is extend the model to every city. To do this, I'm going to start off with a couple of bits of code I'm going to copy and paste in. Here I'm first of all going to create a new data frame where I've nested the data. I'm going to have a data frame where I've got one row for each city, and then inside that data frame, I've got the data for each individual city.

![Below the residual plot, the R Markdown document lists questions about the trend and 2010, followed by an empty code chunk under “Extend the model to every city.”](images/01019.jpg)

Preparing to extend the model to every city.

This is a useful data structure for the data that we're working with. I'm going to wrap my model up into a function because that's going to make it easier to apply, and then I'm going to do some tricks with `mutate` and with some functions from the purrr package. These are tools, `map` and `map2` and these group data tools, that allow you to quickly generalize. Once you've done it for one area, how do you do it for all of the areas?

![The code groups and nests data by area, defines a monthly linear model, then uses map and map2 to fit models and add residuals before unnesting them.](images/01063.jpg)

Code for modeling each area.

I'm going to skim over that for now. You'll learn all about that in detail in due course. But you can now see for all of these cities, I've got this residual, what's the difference from the monthly.

![The displayed table has 11,424 rows and 11 columns. Its first rows show monthly records for Albuquerque in 2008; the residual column is not among the seven columns currently visible.](images/01084.jpg)

The combined detrended data.

Then I'm going to go up here. I'm going to find my original plotting code, and now instead of plotting `F1_units`, I'm going to plot the residuals from the model. That doesn't work because I also forgot to change the data frame. We get a few errors. I'm going to do a quick check here to see if that fixes it.

![The log-scaled plot shows city lines and a blue smooth curve. Warnings report NaNs, infinite values and thousands of removed rows.](images/01129.jpg)

The residual plot appears with warnings.

Something weird is going on there. The problem was I had copied and pasted that code from previously where I'd added that log y scale. I didn't need that here because I've incorporated that log transformation into my model.

![The blue smooth falls below zero around 2008, dips again around 2011, then rises steadily after 2012. The individual city lines remain highly variable.](images/01150.jpg)

Residual plot after removing the log y-scale.

Again, I'm brushing over all of these really important details, but you can see what we've got now is this plot that's much, much easier to see the long-term trend now that we've removed those short-term patterns.

![In RStudio, faint residual lines for individual areas surround a blue smooth curve. The curve drops, has a second dip, then rises gradually.](images/01163.jpg)

Long-term trend after removing monthly variation.

## Recap

Let's quickly recap: what did we do in this data analysis? We started off by loading the tidyverse. That's the suite of R packages we're going to use a lot in this class. Then we read in the data.

We did a little bit of tidying of the data, making sure that we've got useful variables like splitting that date variable up into month and year, getting rid of those variables we're not interested in. Then we did some super quick EDA to get a quick idea of what's going on in this dataset, just counting. Counting is a super duper useful technique. Use it all the time.

Then we dived into a visualization. Pretty much the rest of the analysis was motivated by this one visualization. How can we take this one visualization and make it useful, make it more useful? We made it more useful by first focusing in on the bigger cities.

Again, now that you've done this for the big cities, you probably want to look at the smaller cities. Then that got us to here. We did some manipulations of the plot. We added a log scale. We added a smooth curve. That helped a lot.

But at some point, we have to move away from just visualization and think about, well, could we use a model? Could we partition this pattern into this short-term monthly variation and a longer-term smoother trend? We did that first with Houston. Great problem-solving strategy: if you've got a big, complicated problem to solve, start with one small piece, solve it, and then generalize your solution to all of the cities.

Then that ends up with this final plot, which I think is quite interesting because it tells us, like, hey, there does seem to be some pattern that's affecting all of these metropolitan standard areas. You can see that there's some decrease. That uptick in 2010 wasn't just Houston. It was everywhere or most places. It dropped down and then gradually been increasing over time.

Of course, this plot raises a whole bunch of other questions. You can see some cities that do seem to be dropping off again. You might wonder, well, what's different about those cities? Can we explain more of this variation in here? Again, all great stepping-off points for the next part of your data analysis.
