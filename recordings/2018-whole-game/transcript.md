# Whole game

Hi. In this data analysis, I'm going to do a quick run-through of a fairly realistic analysis of a dataset that I found on the web about some building permits. It's a little bit unauthentic because I've worked through it a couple of times to make sure I can show you some interesting things, but you're going to see everything I'm doing as I work through this data analysis.

I'm going to work in an R Markdown document, and I'm going to start off with the title, and I'm going to start by loading the tidyverse, which is the suite of R packages that we're going to use to do all the data analysis.

## Reading building permit data

The first thing you always have to do in a data analysis is load the data. I have this copied already, and this came from Texas A&M's Real Estate Research Center. I'll load that.

As I work through this analysis, I'm going to write code, but I'm also going to write some text that's going to remind me where these things have come from. I'm going to load this in, and I'm going to call this `permits_raw`, and this is a CSV file. I'm going to load that in, and then I'm going to print it to see what's going on.

When we read this in, readr, the package that powers this, is going to tell us all of the column types, and then I printed it out to see what's going on. The first thing I need to fix here is this null value. In R, we use `NA` for missing value. I'm going to tell `read_csv()` what to do.

Let's rerun that and reprint it out, and now you can see we've got this specially formatted `NA`, which is short for not applicable or missing. To quickly explain the data, the area is a metropolitan standard area, which is how the census divides up the country into big cities. We've got the date, which is month/year. That's currently stored as a character vector or strings, which is going to make it hard to plot, so we'll fix that shortly.

Then we've got F1, that's one-family house. We've got F2–4, that's a house with two to four families in it. And we've got also, if we scroll across, F5, which is a five-plus-family house. Then we have the units, which is number of buildings. We have the change in units. Then we've got the value, which is the average value of building, and then the value change, which is the change in the value.

## Tidying dates and selecting columns

You'll see the data goes back quite a long time, so I'm going to start off by looking at the last 10 years of data. I'm going to create a new data frame called `permits`. If I want to filter by year, I need a year variable first.

I'm going to use this function called `separate()`, which is going to split date into month and year. How do I want to split it up? I want to split it breaking up on this slash character. Then because month and year are integers, I'm going to ask `separate()` to split them up.

We get an error because of a spelling mistake. `permits_raw`, rerun that code and rerun this and see what happens. We get month and year. That looks good.

Now I want the last 10 years of data. I'm going to say the year should be greater than 2007. And the one other thing I want to do here is there's a bunch of these change variables. I don't think it's a bad idea to distrust any computation that someone else has done. Maybe they've done it correctly, but you always want to verify that, and we can do that pretty easily ourselves.

I'm going to get rid of all of the variables that end with change. Now we've got about 44,000 rows and about nine columns.

## Exploring permits over time

Now that I've got the data in a very basic shape, I'm going to do some very basic EDA to get a sense of what's going on with this dataset. A useful tool for that is a count. I'm going to say count by year, and again, it's pretty common in a data analysis, so I've got to assign that to a variable.

You can see we've got about 45,000 records per year, maybe a little less in 2015 and 2016, 2017. I could also break it down by area, and you can see most of them have 119 observations.

I'm going to use a pretty useful little trick here. I'm going to do a double count. I'm going to say now count how many had that count of area. You can see that there was one area that had 47 records, 16 areas that had 84, and 364 that had all 119 records. It's useful to give me a little idea of what's going on.

For this analysis, I'm going to focus on single-family homes, and I think it's a good idea to start with a quick visualization of that. I want a time series, so I want time on the x-axis. Let's fix that now. I need a new variable.

I'm going to recreate date very quickly in lubridate. I'm going to take month minus 1 and divide it by 12 and add that onto year. January of 2007 will be 2007, February will be 2007 plus a little bit. I want date on the x-axis. I want to put the number of single-family dwellings on the y-axis, and it's always a good idea to start out with points.

I get an error because I didn't spell the name correctly. Let's turn this into a plot, which is not very useful because most of the data is in this big black blob down at the bottom. Let's turn this into lines, which is also not very useful because we get one line. I need to tell it how to break it up into lines. I need to tell it how it's grouped, and it's grouped by area.

This helps a little bit. We can see a few of the bigger cities, but most of the data is this big black blob down here at the bottom again. Let's weed things down a bit. Let's focus on a smaller subset, and let's focus on big cities.

It's possible that this is going to bias our results because maybe big cities are different to small cities in some way. But even taking that into account, I think it's a good place to start with the places you've got the most data. If this was a real data analysis, you'd later come on and extend those same ideas and look at all of the cities and not just the big ones.

## Focusing on larger cities

Let's start by figuring out which are the big cities. We want to summarize `permits`. I want to group it by area, and then I'm going to compute the average number of single-family dwellings built each month. I want to see the ones that are the biggest, so I'll arrange that in descending order.

Houston's right there at the top: 2,500 new building permits for single-dwelling homes every month, then Dallas, Atlanta, Phoenix, Washington, Austin, and so on. I want to save this to a variable, `F1_units`, and then I'm going to look at all of the cities that have greater than 100 every month. That gives us about 100 rows.

This gives us 100 cities, and now we need to go back and find all the permits for those cities. I'm going to do that with a `semi_join()`. This is going to say give me all of this permits data that matches these cities that I've picked out. Let's print that out again.

I'm going through all of these functions really quickly. You're not going to know what most of them do, but that's fine. You'll learn what they do over the course of the semester. But for now, focus on this process. I try out something, I look at the result, and then see how that's going.

I've now got 11,000 rows, and let's go up and redo this plot. Now instead of all of the permits data, I'm going to look at the permits data for the bigger cities. That makes things a little better. We've got rid of a bunch of these little cities down the bottom. It's still pretty hard to see what's going on.

One quick trick I can do is make the lines transparent. I can add some alpha transparency. Makes things a little better. Now we can't see the big cities, but we can see what's going on in the smaller cities, and of course, it should be using `big` here. Helps a little bit.

Another thing that's sometimes helpful is maybe I could try doing a `log10` transformation. A log transformation is often useful when you've got data that spans multiple orders of magnitude. We've got these really big cities like Houston as well as much, much smaller cities. Let's try that. That seems to do quite a good job of shrinking the biggest cities down and expanding the smaller cities up.

Now it looks like we can see that maybe there's some kind of common pattern going on within a year, and then maybe there's some sort of common long-term trends. One easy way to make those long-term trends a little easier to see is to add on a smooth line. Let's do that. See what happens.

This is interesting. We can start to see maybe that there's some sort of long-term structural things that are affecting many cities. But it's still a little hard to see because we've got these two problems: we've got this strong pattern within the year, and the cities are still spread out. Can we do better?

## Seasonal patterns in Houston

To do that, we're going to use a model because models are really powerful tools for partitioning the signal. We're going to try and partition this pattern, this signal, into this monthly component and then what's left, maybe this smoother long-term trend. It's going to be easiest to do that if I start by focusing on just one city.

I'm going to find the city, and I can't remember exactly what the name of Houston's metropolitan statistical area is, and it's quite long, so I'm going to use a little string, a regular expression function, to look for all of the areas that contain the word Houston. I want to check that worked. That looks good. They've got 119 records about Houston, The Woodlands, and Sugar Land.

Now I'm going to redraw that plot with this one city. With this one city, you can see it looks like there's a pretty strong seasonal trend. We could maybe pull that out even more by putting month on the x-axis and drawing a separate line for each year. Then since we found the `log10` scale useful before, let's try it again here.

I think there's some sort of evidence of a strong seasonal pattern here. You can see there's more building permits earlier in the year than in winter.

This raises a whole bunch of questions in my head, and I'm jotting them down. I'm not going to solve them right now, but is this pattern the same everywhere? What drives it? Is it the weather?

Maybe it's the weather because fewer houses are built in winter, but why is that? Because Houston in July is less pleasant than Houston in December. It's a little weird to see this pattern in Houston where anything to do with the weather is nicer in winter than it is in summer.

But let's try and extract that pattern out. We're going to do this by using a linear model. In this class, we're going to use a little package called modelr, which helps us out with a few things.

I'm going to create a model of Houston, and what I'm going to try and do is predict the number of units based on the month. I'm going to treat that month as a categorical variable rather than a continuous value. I don't believe this model is a good model. I know there's other stuff going on here. I'm using it as a way to partition the signal into this monthly effect and what's left.

First of all, I can look at what this model captures. I'm going to use this `add_predictions` function. That's going to add a column of predictions to my data frame. It's called `add_predictions`, and if we scroll across, you'll see this new column called `pred`.

I'm going to plot this. I'm going to plot the date on the x-axis, the predicted values on the y-axis, and then draw that with a line. You can see what this model has captured is this repeating seasonal pattern.

What might be more useful is to look at the residuals from the model: rather than that monthly signal, what remains after we remove that monthly signal. I'm going to use exactly the same code, but instead of adding predictions, I'm going to add residuals, and that variable is called `resid`.

This is, I think, quite interesting and quite useful because now that we've removed that strong monthly pattern, we can see the longer-term trends much more clearly. We can see there's this big jump around 2010 and a steady increase and then maybe a slight decrease. We could certainly think more about that, like what's driving this trend, what happened around 2010. Lots of good questions that we could continue on with.

## Modeling all metropolitan areas

But what I'm going to do next is extend the model to every city. To do this, I'm going to start off with a couple of bits of code I'm going to copy and paste in. Here I'm first of all going to create a new data frame where I've nested the data. I'm going to have a data frame where I've got one row for each city, and then inside that data frame, I've got the data for each individual city.

This is a useful data structure for the data that we're working with. I'm going to wrap my model up into a function because that's going to make it easier to apply, and then I'm going to do some tricks with `mutate` and with some functions from the purrr package. These are tools, `map` and `map2` and these group data tools, that allow you to quickly generalize. Once you've done it for one area, how do you do it for all of the areas?

I'm going to skim over that for now. You'll learn all about that in detail in due course. But you can now see for all of these cities, I've got this residual, what's the difference from the monthly.

Then I'm going to go up here. I'm going to find my original plotting code, and now instead of plotting `F1_units`, I'm going to plot the residuals from the model. That doesn't work because I also forgot to change the data frame. We get a few errors. I'm going to do a quick check here to see if that fixes it.

Something weird is going on there. The problem was I had copied and pasted that code from previously where I'd added that log y scale. I didn't need that here because I've incorporated that log transformation into my model.

Again, I'm brushing over all of these really important details, but you can see what we've got now is this plot that's much, much easier to see the long-term trend now that we've removed those short-term patterns.

## Recap

Let's quickly recap: what did we do in this data analysis? We started off by loading the tidyverse. That's the suite of R packages we're going to use a lot in this class. Then we read in the data.

We did a little bit of tidying of the data, making sure that we've got useful variables like splitting that date variable up into month and year, getting rid of those variables we're not interested in. Then we did some super quick EDA to get a quick idea of what's going on in this dataset, just counting. Counting is a super duper useful technique. Use it all the time.

Then we dived into a visualization. Pretty much the rest of the analysis was motivated by this one visualization. How can we take this one visualization and make it useful, make it more useful? We made it more useful by first focusing in on the bigger cities.

Again, now that you've done this for the big cities, you probably want to look at the smaller cities. Then that got us to here. We did some manipulations of the plot. We added a log scale. We added a smooth curve. That helped a lot.

But at some point, we have to move away from just visualization and think about, well, could we use a model? Could we partition this pattern into this short-term monthly variation and a longer-term smoother trend? We did that first with Houston. Great problem-solving strategy: if you've got a big, complicated problem to solve, start with one small piece, solve it, and then generalize your solution to all of the cities.

Then that ends up with this final plot, which I think is quite interesting because it tells us, like, hey, there does seem to be some pattern that's affecting all of these metropolitan standard areas. You can see that there's some decrease. That uptick in 2010 wasn't just Houston. It was everywhere or most places. It dropped down and then gradually been increasing over time.

Of course, this plot raises a whole bunch of other questions. You can see some cities that do seem to be dropping off again. You might wonder, well, what's different about those cities? Can we explain more of this variation in here? Again, all great stepping-off points for the next part of your data analysis.
