# dplyr tutorial (1/2)

Today, hopefully, you're here to learn about dplyr, and to give you a little bit of context, I'm interested in data manipulation in the context of data analysis. You've got raw data coming in one side, understanding, knowledge, and insight coming out the other. Today we're going to be focusing on data manipulation, but I see this as being part of the cycle of other data analysis or data science tools.

To me, there's four main tools for data science. The first is data tidying, getting your data into a form that's suitable for analysis. In this diagram, I've drawn this little short arrow, but as many of you have worked with real data, you know often the arrow is all the way around on the other side of the room. Often one of the most challenging parts of doing a data analysis is getting the data in the right form that you can work with it.

![A short arrow leads from Tidy to Transform. Curved arrows connect Transform with Visualise and Model; the slide notes that visualization surprises but does not scale, while modeling scales but does not fundamentally surprise.](images/00061.jpg)

The data science workflow

Once you've done that, you'll often do some basic manipulation, data transformation. You'll create new variables that are functions of existing variables. You might do a little bit of aggregation, and so on. That's mostly what we're going to be talking about today.

But it's also important to bear in mind that you're doing this to fit into a cycle. You want your tools to easily plug into the other. You want your manipulation tools to easily plug into your data visualization and modeling tools.

Visualizations are great because they uncover the unexpected. They help you make precise your questions about the data. But the problem with visualizations is that they fundamentally don't scale.

On the other hand, the complementary tools—statistical models, machine learning, data mining—whenever you've made a question sufficiently precise that you can answer it with a handful of summary statistics or an algorithm, you've got a model. Models are great because they scale, but they don't fundamentally surprise you. A linear model is never going to tell you your data is nonlinear.

In any real data analysis, you're going to be circling between these tools multiple times. You might start by looking at a plot. Based on that plot, you develop a model. You then take some predictions from that model. You transform your data to look at the residuals. You visualize those, and so on and so on.

Whilst today we're going to be focusing on data manipulation, data transformation, the goal is to have tools that embed seamlessly into your data analysis process. The family of tools that I've been working on and others at RStudio are working on have recently undergone somewhat of a change. If you're interested in hearing more about that, I'm going to be talking about that in my talk on Tuesday.

For data tidying now, the tidyr package, which is another update of reshape and then reshape2 and now tidyr. plyr has become dplyr, and ggplot is in the process of turning into ggplot2. As you'll see today, there are some very important commonalities that underlie all of these tools that make it easy for you to use them.

Today we're going to talk about data manipulation. We'll start with a little intro to the data we're going to be using, then talk about single-table verbs, a little bit about data pipelines, some more complicated types of filtering and grouping, joins, a very general `do` operator, and then I'm going to talk very briefly at the end about how all the tools you've learned today working with data frames also apply to databases as well.

![The words Filter, Select, Arrange, Mutate, and Summarize appear in large colored text over a wooden table.](images/00225.jpg)

Single-table data manipulation verbs.

![The shirt reads “$DO || ! $DO ; try” followed by “try: command not found,” playing on the word “do” as the speaker introduces the do operator.](images/00237.jpg)

A programming joke on a T-shirt.

But before we begin, I want to start with the caveat. The bad news is whenever you're learning a new tool, for a long time you're going to suck. It's going to be very frustrating. But the good news is that that is typical, it's something that happens to everyone, and it's only temporary.

Unfortunately, there is no way of going from knowing nothing about a subject to knowing something about a subject and being an expert in it without going through a period of great frustration and much suckiness. But remember, when you're getting frustrated, that's a good thing, that's typical, it's temporary. Keep pushing through, and in time it will become second nature.

## Loading the data

With that said, let's get started. We're going to be looking at four interrelated data sets today. I have given you them in an RStudio project. If you've downloaded the code and data, you can double-click on this `.Rproj` file. If you are not using RStudio, my apologies, but you can change your working directory and I'll assume you'll be okay with that.

![The slide says projects isolate code and results and let users resume work. It names the project file dplyr-tutorial.Rproj and notes that there is one R file per section.](images/00299.jpg)

RStudio projects

In this directory, we've got the scripts, which mostly correspond to what we're going to be working through today, and then we have got four data sets. I'm going to tell you about the data.

We've got these four data sets. The first one is the main one we're going to be looking at. This is not a huge data set, but it's reasonably sized, about 200,000 observations. This is every flight that departed from Houston in 2011.

![The slide lists flights with 227,496 rows and 14 columns, weather with 8,723 by 14, planes with 2,853 by 9, and airports with 3,376 by 7.](images/00347.jpg)

Four flight-related data sets

And then we have got three data sets that we can join with this data set that provide useful additional metadata. We have some data about the weather for each hour. As you can imagine, if we're looking at flight data, you might be interested in what causes flight delays. The weather is obviously a cause of that.

![The script reads flights, weather, planes, and airports from CSV files as tbl_df objects and converts the flight and weather dates. The environment is still empty while the script is being sourced.](images/00361.jpg)

Loading the four flight-related datasets in RStudio.

![Flights has 227,496 observations and 14 variables. The smaller airports, planes, and weather datasets are also listed; the open flights viewer is blank.](images/00373.jpg)

The four datasets appear in the RStudio environment.

You might also be interested in: are there planes that are consistently delayed? We have some information about the planes that are flying these routes, when they were built, what type of plane they are, how many people they seat, and so on. And then we have some information about the airports that the flights are flying to, which is mainly their location so you can plot them on a map.

To load this data in, I'm not going to talk to you about this code. It's there in the first file. To get started, you're going to want to source that file in. That is going to create these four data sets.

The only thing that you might not have seen before is this `tbl_df` function. What that is going to do is turn these data frames into dplyr's `tbl_df` objects, which are almost identical in every single way to data frames except when you print out a `tbl_df`, it does not print out 10,000 rows. It will only print out the first 10 rows.

It gives you some summary information about what's going on in that data set. It prints all the variables that fit on one screen. I might make this a little wider. If they don't fit on the screen, it gives you a little summary: the names of the variables and what type of variable they are.

Yep? It's identical in every way to a data frame except when you look at the class, it is two additional things. If a package doesn't know about dplyr, it would treat it exactly like a data frame. In fact, it is a data frame. It's a special type of data frame.

![A class(flights) command is being entered below the compact table output; no result is shown yet.](images/00469.jpg)

Checking the class of flights.

We've got flights data, about 200,000 observations, weather, which is about 8,000, these planes, about 3,000, and then about 3,000 airports.

Now that you've introduced yourselves and hopefully have some questions to ask about the data, we're going to dive in and learn the first five important verbs associated with dplyr. My contention is if you know these five verbs and combine them with another tool we'll learn about shortly, this will solve 90%, say, of your data manipulation problems. That's really important because now when you have a data manipulation problem, instead of thinking, well, there's like a thousand functions in base R, which one of those is the one I need? Now you need to look through these five verbs.

The first verb is `filter`, where you're going to select rows based on the values of their variables. You might also want to focus on a certain number of columns or variables—that's `select`. You might want to reorder the rows, or `arrange` the data frame. You might want to add new variables that are functions of existing variables, or finally, you might want to reduce multiple values down to a single value.

![The completed list adds summarise, which reduces variables to values.](images/00565.jpg)

The five dplyr verbs.

All of these functions work exactly the same way. The first argument is always a data frame. The subsequent arguments tell you what to do with that data frame, and then they always return a data frame. None of these functions modify in place, so whenever you use them, if you do want to modify your data frame, you're going to have to assign the results.

![The slide states that the first argument is a data frame and subsequent arguments specify what to do with it.](images/00577.jpg)

Shared structure of dplyr functions.

A lot of the times I'm going to run the code and show you the results on screen and then throw it away. That's great for teaching, but obviously when you're doing a real data analysis, you want to save what you've done.

To illustrate these, I'm going to start with a very simple five-row data frame, which I'm also going to show on the slides. `filter` allows you to select rows that match some criteria. Here we're going to say `filter` `df`, we want all the rows with color equals blue. This is the input and this is the output. If you've used `subset` before in base R, this is very similar.

![The five-row input has blue rows with values 1, 3, and 4, and black rows with values 2 and 5. `filter(df, color == "blue")` returns only the three blue rows.](images/00620.jpg)

Filtering rows by color.

If you're looking to see if a value matches one of multiple values, you can use `%in%`, and then there's a whole set of other operators: the regular logic, the numerical comparison operators, greater than, greater than or equal to, so on and so on, not equal, equal, and member of the set. You might also want to use the Boolean algebra: or, and, not, and exclusive or. I'm showing these here as a reference. Hopefully if you've used R a little bit, you're familiar with these already.

![`filter(df, value %in% c(1, 4))` returns the two rows with values 1 and 4, both blue.](images/00641.jpg)

Filtering for multiple values with `%in%`.

![Venn diagrams illustrate OR, AND, NOT, and exclusive OR; a list shows numerical comparisons and set membership. Red boxes emphasize `|`, `&`, `==`, and `%in%`.](images/00647.jpg)

Reference for comparison and Boolean operators.

There are two main things to be cautious of. When you're working with vectors, you want to use the single bar and the single ampersand. If you're working with scalars, if you're working with single numbers, like you're using an `if` statement, that's when you use the double bar or the double ampersand. But here we're going to be working with vectors of values, so we want to always use the single vertical bar or the single ampersand. We'll talk about this very shortly.

## Find all flights:

What I want you guys to do is practice using `filter` by extracting the flights that match these criteria. First of all, all of the flights that went to San Francisco, all of the flights that were in January, or all flights that were delayed by more than an hour, or they departed between midnight and 5:00 a.m., or when the arrival delay was twice as much as the departure delay or greater.

![The slide also asks for flights delayed more than an hour, departing between midnight and 5 a.m., or with arrival delay more than twice the departure delay.](images/00725.jpg)

Additional flight filtering criteria

I'll give you a few minutes. I'll circulate around and help you. Again, there's only one of me and there's a lot of you, so if you get stuck on my behalf, please feel free to ask your neighbor for help.

Let's have a go at how you might tackle this. We want to find all the flights that went to SFO or Oakland. You might start like this. There's 2,800 that went to SFO.

![The console runs `sfo <- filter(flights, dest == "SFO")` and displays a data frame with 2,818 rows and 14 columns.](images/00760.jpg)

Filtering flights to SFO

A common mistake when you're first using R, you would say I want the destination to equal San Francisco or Oakland. You do that, that's not going to work. You either have to be very explicit and say destination equals SFO or destination equals Oakland, or use the `%in%` operator. That's all of the flights whose destination was San Francisco or Oakland.

![The %in% and explicit OR commands each return a data frame with 3,508 rows and 14 columns. The first displayed rows match.](images/00793.jpg)

Comparing the two destination filters.

In January, that's a tricky one. The easiest way to do that is, in this case, I know the first flight was January 1st, so I can say give me all the flights before the 1st of February. That didn't work, surprisingly—oh, it's 2011. Let's see if we need that. That gets us 18,000 flights in January.

![The console shows a local data frame with 18,910 rows and 14 columns; the displayed dates begin January 1, 2011.](images/00828.jpg)

January filter results.

Again, between midnight and 5:00 a.m., there are two ways you can write this. Probably you might have written this: all of the flights where hour is greater than or equal to 0 and hour is less than or equal to 5. With `filter`, you can also supply multiple arguments to it, and those arguments are all ANDed together. There's no real benefit to doing it this way rather than this way, except maybe one day we might be able to figure out how to do these in parallel and it might be twice as fast if you do it this way.

![Both forms return a data frame with 2,532 rows and 14 columns, with the same first rows displayed.](images/00872.jpg)

Hour filters produce matching results.

Finally, all the flights delayed by more than an hour. There are two delay variables here, the departure delay and the arrival delay. I should have mentioned if it's a negative delay, that means it arrived early or departed early. We can find all the flights that were delayed by more than an hour: 10,000 flights. I assume you've all flown in the US, so you're not surprised by this.

![The command `filter(flights, dep_delay > 60)` returns 10,242 rows and 14 columns.](images/00903.jpg)

Flights delayed at departure by more than an hour.

We can also use more complicated expressions in there. We can find all of the flights where the arrival delay is twice as much as the departure delay. These are cases where we have lost time during the flight. These ones we might also want to say, and the departure delay was greater than 0. This flight, we did the logic right. This flight was two minutes delayed departing and it was six minutes late on arrival.

Any questions about `filter`? Yep?

Because it's faster, because it is better defined, it does one thing and it does one thing well, whereas `subset` does multiple things. Finally, you can use `filter` on database tables and it will generate SQL for you.

Will it work on regular data frames?

Yes.

The next verb is `select`, which allows you to pick variables you're interested in. This is most useful if you have a data set that has hundreds of variables and you want to look at a few of them. The syntax is the name of the data frame and then the list of the variables you want to keep. `select` works like the `select` argument to `subset` if you've ever used that, but you can treat the names of variables like their positions. You can use negative to say give me all of the variables that are not color.

![The diagram shows `select(df, color)` retaining all five rows of the color column while dropping the value column.](images/00988.jpg)

Selecting a column from a data frame.

![A two-column data frame becomes a single value column containing 1 through 5 after select(df, -color) removes color.](images/01010.jpg)

Excluding a column with select().

What I want you guys to do now is read the help for `select`. What are the other ways you can select sets of variables? And then see if you can come up with three ways of selecting out the two delay variables from this data set.

If you look at the help for `select`, you'll see that all of these main verbs are documented together and you'll see that I've been courteous to Americans. But if we scroll down, we can see that there are five ways of—at least five extra ways of selecting variables. You can select variables that start with a common prefix, that end with a common suffix, that contain some character string, or that match a regular expression, or you can do a numeric range to say all of `x1` to `x10`. This is my attempt to come up with every way that you might reasonably want to select a variable.

![A documentation excerpt shows starts_with(x, ignore.case = TRUE) for selecting names that begin with x.](images/01059.jpg)

The starts_with selection helper.

A couple of ways you can select these two. You can select them as individual variables. You could say pick all of the variables from arrival delay to departure delay. You could find all of the variables that end with delay or all of the variables that contain delay. There are lots of other ways too.

You could also write this. You could say make a vector of columns using `c`. Inside `select`, variable names, you can treat them like their numeric positions. Anything you can do to a numeric position, you can do with a variable name.

The goal with `select` is to make it easy to refer to your variables by name. It's always a better idea to refer to your variables by name than by position because if your data input format changes and you're referring to variables by position, it's very easy to have code that works but gives you meaningless results because it's using the wrong variables.

The next verb is `arrange`, which changes the order of the rows. If you use a bare variable, it orders it by that. You can order in descending order by using the `desc` wrapper. I don't show you here, but you can add additional variables to break ties if there are ties in this first variable here.

![The code arrange(df, desc(color)) reorders a two-column table so color runs from 5 down to 1, keeping each value paired with its original color.](images/01160.jpg)

Sorting rows in descending order with arrange.

## Your turn

Again, order the flights by departure date and time, figure out using `arrange` which flights were most delayed, and then which flights caught up the most time during the flight. Again, a few minutes to work on this and I'll show you the answers.

![The exercise slide now also asks which flights were most delayed and which caught up the most time during flight.](images/01180.jpg)

Additional questions about flight delays.

If we want to order the flights by their departure date, we could say order it by date and then hour and then minutes. Just want to see ordering by multiple variables. You can see the first flight left on January 1st, one minute after midnight.

![The console output starts with a flight on January 1, 2011, at 00:01. Its `dep` value is 1, while `hour` and `minute` are 0 and 1.](images/01205.jpg)

Flights ordered by departure date and time

I should mention this `dep` variable is the departure time as 24-hour time, but all the zeros got dropped off. The hour and minute are this time split up into those pieces. For example, in this column, there's not going to be many 6s. There's not going to be a 661. No flights left at 61 minutes past 6:00 a.m. This is a weird decimal time.

If we want to find the most delayed, that's a matter of sorting so that our delays are descending. We can see the most delayed flight was 981 minutes. An impressive 16-hour delay. Normally flights aren't delayed that long, not because flights aren't delayed that long, but generally airlines cancel the flights to make their departure delay statistics look better. Similarly, we could do the same thing for arrival delay, which is going to give us a pretty similar message.

![The arrival-delay sort puts a 978-minute delay first. Many of the same flights appear near the top of both sorted tables.](images/01255.jpg)

Comparing departure and arrival delays.

The other thing I wanted to show here is that you can arrange on compound expressions. I wanted to find the planes that made up the most time, that have the biggest difference between their departure and arrival delay. These are flights.

For example, this flight left one minute early and it arrived an hour and 10 minutes early. You can arrange on compound expressions, although generally it's going to be easier to add that as a new variable so you can see what's going on and then arrange by that.

![The console orders flights by descending departure delay minus arrival delay. The first flight has a departure delay of −1 minute and an arrival delay of −70 minutes.](images/01305.jpg)

Flights sorted by time made up in flight.

Why is the ordering descending?

Because I wanted to find the biggest difference. I may have had this run the wrong way. Oh yeah, I see it. Depending on which way around, whether you subtract arrival from departure versus descending or ascending.

Any other questions about `arrange`? `NA`s should always sort to the end, and if they don't, that's a bug. You have to use filters to remove the `NA`s currently. Yeah?

Is there an opposite of descending?

Yes, don't do descending. I believe that if you do descending on descending, that is, if you want an ascending function, you can do that.

It's starting to get more complicated. The next verb is `mutate`, which allows you to add new variables that are functions of existing variables. Here we're adding a new variable called `double`, which is two times our existing `value` variable.

![The example `mutate(df, double = 2 * value)` adds a highlighted column containing 2, 4, 6, 8 and 10 to the original values 1 through 5.](images/01414.jpg)

Adding a column with mutate.

Again, in all of the dplyr functions, you never need to explicitly refer to the data frame that you're working with. That's always implicit. It's going to look for this `value` inside the data frame rather than in your global environment. `mutate` is very similar to `transform` in base R if you've used that.

One big difference with `mutate` is in additional mutations, additional transformations, you can refer to variables that you just created, which you cannot do in `transform` and is a little bit annoying. Here we first double `value` and then we make a new column called `quadruple`, which is two times `double`, a variable we just created. Yep?

![A single `mutate` call creates `double` from `value`, then `quadruple` from `double`. The resulting quadruple values are 4, 8, 12, 16 and 20.](images/01456.jpg)

Using a newly created column in mutate.

How does it compare to `within`?

I think `within` is a hideous monstrosity that no one should ever use. If you want to know more, I can tell you after class.

Your turn to create some variables. See if you can figure out the speed in miles per hour, which flight flew the fastest. See if you can create a new variable that shows how much time was made up during the course of the flight or lost. And then how did I compute the hour and minute variables from that departure variable?

![The slide asks learners to calculate flight speeds, time gained or lost, and hour and minute from departure time. It suggests using `select()` or `View()` to see new variables.](images/01501.jpg)

Flight-data exercise.

If I wanted to compute the speed, that is the distance divided by the time divided by 60 because time is in minutes. If we print that out, unless you make your screen really wide, you can't see everything.

One thing you can do is use the `View` function, which works in RStudio and other R IDEs, which will show all of your variables in a nice scrollable table, or you can always select the variables you want to see. From departure to speed, say. But `View` is a very handy way of viewing a data frame in a nice table.

![The table is scrolled right to reveal time, dist and speed. The top row is flight 1646 to AUS, with a displayed speed of 763.6 miles per hour.](images/01538.jpg)

Viewing flights sorted by speed

And did you change `flights`?

Yes, in this case I modified `flights` because I wanted to create a new variable and modify that original data set to add that new variable, and then I can sort it to find the fastest ones and see 760 miles an hour. Yep?

When you mutate, is there an easy way to specify the position where you want to put that?

No, when you add new variables, they always go on to the end of the data frame. If you wanted to reposition them, there's currently no particularly easy way to do that. You could create a big `select` statement, but that's a pain.

We could create this `delta` variable, which is the difference between the departure and arrival delay. If you didn't care about the direction, you can do whatever R expression you want.

The last thing I wanted to mention is a useful trick. If I have this departure where the first two digits are the hour and the second two digits are the minute, you can use the integer division operator and the modulo operator to extract those pieces out. This is a useful little trick if you want to pull out certain digits from a long number.

Any other questions about `mutate`?

## Grouped summarise

Next I want to talk about a new function, `group_by`, and `summarise` together. You can use `summarise` in regular data frames, but you always get a data frame that is only one row, which is typically not very useful. That's exactly what I said.

![The five values, 1 through 5, are summed into a single-row result with total 15.](images/01667.jpg)

Summarising an ungrouped data frame.

`summarise` is going to give you a one-row data frame. What you're going to want to do is group your data first, and then `summarise` will operate by group. Here we're saying create a new data frame which is this old data frame grouped by colour, and then we're going to summarise this and for each group compute the total by summing up the `value` variable.

![After grouping by color, the result has two rows: blue totals 8 and black totals 7.](images/01682.jpg)

Summarising values by colour.

I'm going to create four useful ways of grouping the `flights` data. We might want to group it by date, we might want to group it by hour, we might want to group it by plane, or we might want to group it by destination.

One thing to bear in mind when you do create all these groupings: dplyr is smart enough that it doesn't create a complete copy of your data every single time. It works the same way as the rest of R. It does it in a lazy way. If you modify one of these data sets, it will have to create a copy, but until you do so, they all point to the same place.

![R code creates by_date, by_hour, by_plane, and by_dest using group_by(). The hourly grouping uses both date and hour.](images/01721.jpg)

Four ways to group the flights data.

Grouping data doesn't create a copy of the data. It does use up a little bit more memory because grouping builds up an index so you know what observations are in each group.

There are also summary functions you can use. Most of these are pretty standard R: minimum, median, maximum. You can extract quantiles.

There are two functions that are special in dplyr: `n()`, which tells you how many observations are in a group; `n_distinct()`, and I should have an `x` there, tells you how many different observations are in a variable. That's the same as doing `length(unique(x))`, but it's a little bit more efficient. You can sum, you can compute means.

It's also often useful to do summaries of logical vectors because when you take a logical vector and treat it like it's a numeric, all the falses turn into zeros and the trues turn into ones. What that means is when you sum a logical vector, it tells you how many trues there were. This would tell you how many values of `x` are greater than 10.

The mean is the sum divided by the length. The mean of a logical vector is the proportion of values that are true. These are useful little tricks.

Then lots of other ways of measuring the variation: standard deviation, variance, interquartile range, median absolute deviation, and so on. These are all standard R functions. I think `IQR` is capitalized.

![The slide lists functions for position, counts and variation, including sd(x), var(x), iqr(x) and mad(x). It also shows sum(x > 10) and mean(x > 10) for counting and finding the proportion of values above 10. The slide writes iqr in lowercase; the speaker notes that IQR is capitalized.](images/01841.jpg)

R summary functions

What I've shown here is the distribution of departure delays. I've got two views of this: one which shows all of the delays and one which shows the delays less than two hours.

![Two histograms show a strongly right-skewed distribution: most departures cluster near zero, with a long tail of delays. The left plot extends to about 1,000 minutes; the right zooms in on delays under about two hours.](images/01856.jpg)

Brainstorming daily departure-delay summaries

What I want you to do with your neighbor for two minutes is quickly brainstorm: given this distribution, given what you know about flight delays, how might you want to summarise this distribution? What function might you want to use? Would you want to use a mean or a median or something else? Take two minutes starting now, talk it over with your neighbor.

We're going to summarise by date. What's one way we could use to summarise the distribution of delays?

We could use the median.

We probably want to use the departure delay. If we run that, we are going to get a new data frame. It has 365 rows, which you should have anticipated. You know how many days there are in a year.

Got one little problem here. Probably want to use `na.rm = TRUE`. Let's do that. How else could we summarise it?

The mean's another obvious one. Let's assume we've got that. What else might you want to see?

![The median calculation now includes na.rm = TRUE, and a mean calculation is being added. A faint previous output shows dates and their median departure delays.](images/01939.jpg)

Adding another daily summary

90% quantile.

90% quantile. We've got max. Typing all of this `na.rm = TRUE` is going to get tedious real fast. I'm going to filter it and say I want all of the ones that are not missing.

That way I can drop this off and not bother typing it. That's the median, the mean, the maximum, and then something in between. We can get the 90th quantile. Remember how to use that function. Any other ideas?

![The code filters out missing departure delays, then calculates the median, mean, maximum and 90th percentile by date. The result has 365 rows and five columns.](images/01975.jpg)

Daily departure-delay summaries.

Is there a way to, for example, compute more than just the 90% quantile? If I want to have, say, five different quantiles, do I have to type them—

Currently you have to type them in like this, but there will be some way in the future that lets you do that.

We could also do some thresholds, where we could say, first of all, what's the proportion that are delayed?

That is the average of all of the ones where the delay is greater than zero. That is surprisingly high. But you might say, who really cares if it's only a five-minute delay or a 10-minute delay? I might say arbitrarily, a 15-minute delay, that's not bad.

Why are we looking at departure and not arrival?

![The completed summary adds delay15 = mean(dep_delay > 15). In the 365-row daily output, January 1 has about 62% of departures delayed and 24% delayed by more than 15 minutes.](images/02047.jpg)

Comparing two departure-delay thresholds.

Equally you might say, it might be better to think about the impact on our arrival. That's what really matters because someone's picking us up at the airport and our flight is now delayed by an hour and they're getting angry. We could switch all this to arrival delay too, and the results are pretty similar.

15 minutes is kind of arbitrary. You could look at a few other ones if you wanted to do that. Yes. Which functions? You could, but I'm not sure that you would want to.

There's two problems. First of all, this is a reasonable thing to do. Currently, though, when you summarise, it has to reduce to a single number, not multiple numbers. Again, a future version of dplyr will let you summarise multiple numbers at some point in the future.

What did I do? This is what I did. You have to have `na.rm` everywhere, or you can filter out all of the flights that have missing departure delays.

![An alternative omits na.rm from the summary calculations and filters flights with !is.na(dep). The filter uses flights rather than the grouped by_date object.](images/02128.jpg)

Filtering missing values before summarising.

## Data pipelines

This brings me to my next point. In any real data manipulation task, you're probably not just going to use one verb, but you're going to string multiple verbs together. First of all we group it, then we filter it, then we summarise it. We want some way to express that more naturally or more simply, which is the idea of having a data pipeline.

What I want you to do quickly, just take a minute, talk this over with your neighbor. What does this snippet of code do? You've got one minute starting now.

![The code filters out missing departure delays, groups flights by date and hour, calculates mean delay and flight count, then keeps groups with more than 10 flights. The operations are nested, so they must be read from the inside out.](images/02173.jpg)

A nested sequence of data operations.

This looks pretty complicated, but if you carefully parse it, you have to start from the innermost thing. We're going to start with the flights data, then we're going to filter it to remove any missing delays, then we're going to group it by date and hour, then we're going to summarise it to compute the average delay and the number of observations in that hour, then we're going to filter it to only look at the hours that have more than 10 flights.

It's not too complicated, but we have to read it in quite an unnatural way, to read inside out. The arguments to `filter()` are quite far away. Instead, what we're going to talk about after the coffee break is this pipe operator, and you'll see that that makes the code quite a lot easier to read.

## Pause

The coffee is outside now. Let's have a coffee break and come back at 3:40.

About this operator called the pipe operator. What this does is take the thing on the left-hand side of the pipe and put it as the first argument of the thing on the right-hand side. The advantage of this is it allows us to take something like this, which is pretty hard to read, and transform it into something like this.

![The slide shows `x %>% f(y)` as equivalent to `f(x, y)`. A pipeline filters missing delays, groups flights by date and hour, calculates mean delay and count, and retains groups with more than 10 flights. A hint suggests reading `%>%` as “then.”](images/02256.jpg)

Rewriting the flight-delay calculation with pipes.

This is pretty easy to read, particularly if you pronounce this operator as “then.” We can read this: take flights, then filter it to remove any values with a missing value for `dep_delay`, then group it by date and hour, then summarise it, computing the average delay and the number of observations in the group, then filter it to look at all of the observations where `n` is greater than 10.

This pipe operator allows us to form chains of complicated data transformation operations that are made up of very simple pieces. The goal is you make something complex by joining together many simple things that are easy to understand in isolation.

## Your turn

I want to give you some practice using that with these three challenges. Which destinations have the highest average delays? Which flights happen every day and where do they fly to? Then on average, how do delays vary over the course of a day? If you're going to do that, probably look at the non-cancelled flights.

![The slide asks which destinations have the highest average delays and which flights, identified by carrier and flight, happen every day and where they fly.](images/02334.jpg)

The first two pipeline challenges appear.

These three challenges, they're relatively simple, but you're going to need to string together multiple of these verbs we've seen before. You might have to use `arrange()` and `group_by()` and `summarise()` and `filter()` in some order. Have a go at joining those together. Again, if you get stuck, I'll come around and help you out, or better, ask your neighbor.

## Which destinations have the highest average delays?

Do. We start with the flights. What are we going to do to that?

Filter to remove NAs.

Yep, we can remove the NAs. Let's do arrival delays. What next?

![The console begins a pipeline with flights %>% filter(!is.na(arr_delay)), under the question of which destinations have the highest average delays.](images/02381.jpg)

Filtering missing arrival delays

Group by.

Group by. Group by is a fundamentally statistical operator. You're saying, what is the unit of interest in this analysis? In this case, it's the destination of the flight.

Then for each destination, what we want to summarise, I'm going to say let's use the mean delay. The other thing I think you always want to do whenever you do a group-wise summary is you always want to record the number of observations in each group. Because when you start looking at these averages, if there's a destination that has the highest average delay, but only one flight flew there, then that's probably not as interesting. Then if we want to focus on the most delayed flights, we're going to arrange it in descending mean.

Let's run this. It worked. You can see this is a good example. There's this airport, BPT, which, I think I've googled this before. That is Jack Brooks Regional Airport in Port Arthur, Texas.

There are only three flights that flew there the entire year. You're not going to trust this average that much. What we might want to do is filter out all of the flights where there's less than 10 observations. We'll run that pipeline.

![A pipeline groups flights by destination and sorts their mean arrival delay in descending order. BPT ranks fifth, with a mean of 14.33 minutes based on only three flights.](images/02469.jpg)

Mean arrival delay by destination.

Again, I've constructed this pipeline by typing every step and it worked, which I have to say I'm slightly amazed at. But generally when you're creating pipelines, you want to do it a step at a time. This is one reason that I think the default printing is really important because you can print out the result of every stage and you can see, does that look right or not?

If you have a normal data frame, it will print all of it, right?

Yes. If you have a normal data frame, it will print the whole thing. You can always take a normal data frame and the first thing you can do on a pipe is pipe it into `tbl_df()` and turn it into a data frame.

The other thing that's useful is you can pipe this into something rather than just printing it. You could pipe it into `View()` if you wanted to see more of the data. That's kind of interesting.

If you wanted to step through it, you could do something like this, maybe. We're taking the row number, then taking a modulo 5 = 0, so that's going to give us every fifth. That would be one way to do it.

`View()` currently shows you everything. Well, it shows you the first so many rows. In the future, I think we'll make it so it shows every row in a way that's reasonably efficient. The other thing that's useful is to pipe it to `str()` so you can see exactly what variables you've created and if they're the right type and so on.

Or if you're so inclined—

Could you put in two functions like `head()` and `tail()` after each other?

You can't. You want a pipeline that has a split in it, right? You want to have a pipeline that one pipe goes to `head()` and the other pipe goes to `tail()`.

No, I want to show `head()` and `tail()`.

Oh, at the same time. Yeah, a data table does that by default, and I think that's a nice idea. The reason dplyr doesn't do it is because you can do that for data frames, but you can't in general do that efficiently for database queries. You can always use `tail()` if you want.

There's another handy keyboard shortcut in RStudio, which I suspect no one knows about because the only reason I know about it is that Joe, who added it, told me about it. There's this command called Rerun Previous. Has anyone used Rerun Previous before?

What that does is, if you've selected a block of code and pressed Command-Enter, now if I modify it, it's annoying: I have to select that block of code again. Or you can press Command-Shift-P and it sends those same lines of code into the R console. This is useful if you want to iterate rapidly on your pipeline. You can easily change things, and maybe I want it in ascending order, and Command-Shift-P and rerun the whole pipe.

![The script and console show the pipeline with a filter requiring at least 40 observations. The resulting table has 114 destinations; BPT is no longer among the displayed rows.](images/02678.jpg)

Rerunning the destination-delay pipeline.

Any questions about that pipeline that we created to solve that problem?

The next one is: which flights happen every day, and where do they fly to? What are we going to start with with that? We want to find which flights fly every day of the year. What's probably the first thing we want to do?

We want to group by.

We want to do that by carrier and the flight number. Now we want to find all flights that flew every day of the year. Any ideas? We're going to summarise. What might we summarise?

We might use the dates.

What, how?

We're probably going to use the date.

![Two pipelines group flights by carrier, flight, and destination, count observations, and filter for counts of 365. A third groups by carrier and flight and filters the original rows.](images/02749.jpg)

R pipelines for finding flights with 365 observations.

What are we going to do with that? Oh, we could do count. We could do count, and then we could filter by, let's give this a name, 365. Now the problem with this is that it's possible this flight flew twice on one day and didn't fly at all on another day.

![The console lists seven carrier, flight and destination combinations, each with 365 records. The counts do not show whether those records cover distinct dates.](images/02770.jpg)

The counting pipeline returns seven groups.

Yeah, this is my solution too. But now I think a better way would be to say count the number of distinct dates. If there's 365 distinct dates, then we know it's flown every day. I think this would give us a slightly different answer.

![The pipeline now continues to an unfinished filter on n, the number of distinct dates. No result is shown.](images/02807.jpg)

Adding a filter to the date count

In this case it gives us the same answer because there aren't flights that fly every day and then fly twice on one day, then not on another. What if we wanted to see what destinations these flights flew to? Any thoughts on that?

We can add it to the group by.

We can add it to the group by. There are other ways we could do this, which we'll see later. But in this case it's easy enough to add that into the group by and see Honolulu and a lot of flights to Newark and Chicago and Seattle and Miami, I think.

The last one: on average, how do delays of non-cancelled flights vary over the course of the day? First of all we want to say they're not cancelled, which I think is `cancelled = 0`. Cancelled has a reason code associated with it.

Then normally, once you've filtered out clearly wrong things, the first step is going to be grouping it. Here we want to group by hour, say, or maybe hour and minute, and then summarise. Again, we want to count how many observations are in each group so we can disregard the delayed flights. Then we could do the mean departure delay. And `summarise`, not `summary`.

Now when you get to this point, it starts to get easier to see what's going on with the visualisation. This is that pipeline I showed you. I might have done it slightly differently. I created a new variable called `time`, which is `hour + minute / 60`. That gives me a floating-point number that smoothly varies over the course of the day.

![The console filters out cancelled flights, creates time as hour plus minute divided by 60, and groups by time. The resulting table has 1,207 rows with time, mean arrival delay, and observation count.](images/02939.jpg)

Summarising arrival delays by time of day.

Group it, summarise it, and then I'm going to do a little ggplot2. Plot it. You can see very early in the day we have this scattered cloud of some plots that are very delayed. What might these be?

![A scattered cluster just after midnight has very high delays, including one near 950 minutes. Delays remain much lower through most of the day, then rise late at night.](images/02963.jpg)

Mean arrival delay plotted against time of day.

The ones from the end of the previous night.

The ones from the end of the previous night. And why are the averages so high, so variable? If we look at those, we scroll up here, these are the ones that have hardly any data. There are hardly any flights that leave after midnight.

These averages are suspicious. We're not seeing much of a pattern. We're seeing individual flights that were delayed a really long time from the previous day. One way we could show that in the visualisation is to make the points proportional to the size, the number of observations, or we could filter it and add some other stuff.

![With sparse groups removed, delays generally rise through the day in a repeating pattern of peaks and dips. Point size still represents the number of observations.](images/03012.jpg)

Delay plot filtered to groups with more than 30 observations.

Exactly, there's no schedule of flights. There's some interesting pattern going on here, which I don't understand. It's possible it's an artifact. But it looks like I added these white lines every hour.

It looks like there's some kind of pattern where delays accumulate over the course of the day, but there's also some weird pattern within the hour where they accumulate and then they drop back a little, which I don't know what's going on. But certainly the suggestion is if you want to leave on time, fly early in the day. Or late in the hour.

Any questions about those pipelines in general or how you can combine these pieces with the pipe operator?

It's easier to read. The sole example is it makes it easier for you to read it and understand what's going on.

No. It saves a little bit of memory, but it's not.

In older versions of dplyr, I used `%.%`. Now I prefer `%>%` for two reasons. First of all, it's easy to type because you can hold your finger on the shift button the whole time. And secondly, I think it's not a symmetric operation. Having an asymmetric operator helps you understand what's going on. The data is flowing from left to right.

Any other questions?

No. Obviously the less data you have to work with, the faster things are going to be. That generally suggests you should filter early on. If you use a database, a database looks at the sequence of all the operations and says, oh, you did this filter at the end, but it would be way more efficient to do that at the beginning.

dplyr doesn't do anything like that. dplyr executes it exactly as you give it. If you can think of a faster way to order the operations, it might be worthwhile to do so.

I'm not going to talk about performance today, but generally, if you've got less than 10 million observations, you won't even have to worry about the performance. It's going to be a few seconds, and it's a waste of time worrying about it because it's not going to take you that long.

The next thing I want to talk about
