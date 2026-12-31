# Tidy Data

What I want to talk about today is tidy data, which is a philosophy that underlies and unifies a lot of my work creating tools for data analysis. This philosophy of data is only useful as much as it helps you do data analysis more easily, so it's very tightly connected also with the idea of tidy tools. The click is not working.

I'll start with an introduction to what tidy data is and then work through a few examples. It turns out that I think there's about five cases of messy data or data that isn't tidy, so I'll work through the three most common of those with some R tools to show you, when you meet these types of data in practice, what you can do to make them easier to deal with.

These are all problems that I've dealt with, things that made me tear my hair out at the time, and the whole idea of this talk and of this framework is to make it easier to deal with data, to make it easier to do data analyses that are better, higher quality, and faster and easier to do.

As I said, tidy data only matters inasmuch as it makes it easy to do things, so I'm also going to need to talk about tidy tools, which are tools that take tidy data as input and return tidy data as output. Then we'll finish up with a case study which outlines how we can use these tools all together, exploring some interesting data on Mexican mortality.

## What is tidy data?

What is tidy data? As I said, it's the format of data that makes data analysis easy. When you're doing a data analysis, you don't want to be constantly thinking, “How do I get the output of this function into the format that this other function needs?” It's data that's easy to model, easy to visualize, and easy to transform.

It's not clean data, but it's a step along that road to clean data. Clean data is data where you're reasonably certain that everything in there is correct. Tidy data is the right structure.

I've taken tidy data away from clean data because I think tidy data tends to be something that's common across many types of data analyses. Data cleaning is something that's almost invariably different for every different type of data, and it's very domain-specific.

As I might talk about a little bit later, when you're cleaning data, you're doing the steps of a data analysis. You're using the same modeling, visualization, and transformation tools that you do when you're doing an ordinary data analysis.

Another way to think about it is relational database theory for statisticians or data analysts. How many of you know what Codd's third normal form is? We get a few hands. If you don't, this is going to give you enough of database theory to either be dangerous or at least help make dealing with your data a little bit easier.

What I have here is a pretty classic data set. It's pretty small. We've only got four numbers here. We've got male and female, pregnant and not pregnant, and some counts.

There are three variables in this data set. What are those three variables? Anyone want to guess? We've got gender, pregnancy status, and some kind of count.

But pregnant and non-pregnant, those aren't variables. Male and female aren't variables, and five isn't a variable. The key idea of tidy data is matching up things in our data like variables and observations to structures in the way that the data is stored.

Here is what I'm going to claim is tidy data. We have each of the variables in a column—pregnant, sex, and frequency—and then we have an observation in each row. This is the basic idea of clean data. Each column is a variable, each row is an observation, and then each table or each file represents data about a single type of experimental unit.

When any of these conditions is not met, then you have messy data or not tidy data. If you want to get your messy data into a tidy format, what do you need to do? I think there are five main causes of messiness. As I said, violating any of the constraints makes your data not tidy or messy.

But there are three particularly common cases that I'm going to talk about and two others that crop up a lot as well. First of all, your column headings or your columns might be values rather than variable names. You might have multiple variables stored in a single column, or you might have variables stored in both rows and columns. I'm going to go through each of these in turn, talk about exactly what I mean, and then show you the tools that you can use to tidy up your data.

The thing that's surprising to me about this framework is you don't need many tools to deal with all of these problems and also all of the problems that I haven't mentioned about all of the other numerous types of variations.

I'm going to be using a couple of functions from the reshape2 package, `melt` and `dcast`. We'll also be using a few functions from stringr. stringr is my attempt to make string functions or regular expression functions in base R consistent, memorable, and useful.

Some of the things in base R are strange, but by and large the base R string functions are pretty good. But there are some things that drive me wild, like when you use the `nchar` function to count the number of characters in a string, the number of characters in a missing value is not missing but two, which is completely irrational to me. I can also never remember, for example, what the `gregexpr` function does. The functions in stringr I've tried to name according to what they do, replacing or subsetting, matching or splitting.

A lot of the time when you're doing data tidying, and even more so when you're doing data cleaning, you need a flexible set of tools for dealing with strings. If you don't know at least a little bit about regular expressions, I think those are one of the most useful tools you can have in your toolbox, and it's something that's worth investing some time on.

We're going to be using one other tool from the plyr package called `arrange`. `arrange` is a wrapper around `order` in much the same way that `subset` is around subsetting. How many of you have used the `subset` function before? How about `transform`? There's `transform`. What about `summarize`? There's a few plyr users, and `arrange`.

These are the four functions that I consider to be absolutely the key four functions for doing data manipulation. `subset` allows you to filter a data frame to select out rows that match your criteria. `transform` allows you to add new columns to a data frame that are functions of existing columns. `summarize` allows you to create new data frames which are functions of columns in existing data frames, typically summaries, hence the name. Then `arrange` allows you to reorder the rows in a data set.

All of these functions work in exactly the same way. They take a data set as input and then they interpret all of their input arguments within the context of that data frame so you're not constantly referring back to the name of the data frame. Those four functions plus some sort of by operator, I claim, will deal with about 95% of your data aggregation needs.

## Column headers values, not variable names

That's a bit of an aside, so let's get back onto data tidying. The first problem is when the column headers are values, not variable names. Here's a sample data set collected by the Pew Foundation exploring the relationship between religion and income.

That's all I'm going to tell you, and I'm going to give you a little bit of a challenge. I'm going to ask you to talk to your neighbor. I'm going to give you one minute, and I want you to figure out what are the variables in this data set. You've got one minute starting now.

This one's pretty easy, so I'm going to give you 30 seconds. What are the variables in this data set?

Religion. That's an easy one. It's already in a column. Income, that's spread across income brackets across the columns. Any other variables? We've got some kind of count.

The idea of tidy data, we want to get those variables into the columns, and we're going to do that. First of all, we'll read the data in, and then to get those variables into columns, we're going to use the `melt` function from reshape2.

The `melt` function, the first argument's the data set we're working with. The second argument is the variables that already appear in the columns. We identified three variables. Only one of those variables appeared in a column: that's religion, so we will supply that there, and then we can look at it.

I'm going to make one other little tweak to that data frame after I've done that tidy before I show it to you. I'm going to rename the variables. Obviously, the `melt` function isn't magical. It can't figure out that those are incomes. It can't tell that these are counts, so I'm going to tell it that, and then I get this result.

The three variables are now in the columns: religion, income, and count, or here I've abbreviated that to `n`. Now this data is tidy.

## Multiple variables in one column

We're going to take it up another notch. We're going to get to a data set that's a little bit more messy, and that's going to turn out to have multiple variables in one column.

Another data set. This data set is from the World Health Organization. It has counts of the number of people of a given gender, of a given age range, in each country, in each year, who have TB.

Here we have an abbreviation for country. It's the ISO2 abbreviation. I'm not entirely sure what AD is, but I think it's Andorra. Again, I'm going to give you a couple of hints. F equals female, U equals unknown, 15–24 is the age range 15 to 24.

One minute, discuss with your neighbor: what are the variables in this data set?

Time's up. What are some of the variables in this data set? A couple that are really easy: country and year, they're already in columns.

Gender, so there's M and F.

Age group.

Age group. Anything else?

It looks like one of the age groups is summarized. 0 to 14 is also—

Yes, we've got some double counting perhaps going on here. We've got 0 to 4, 5 to 14, and 0 to 14. We've got a bit of duplication there. Yep. One other variable in here.

Just the count.

The count, right. You can see with this data, as with a lot of data that I have the misfortune to deal with, there's a lot of missing values here. We'll talk a little bit more about those shortly.

What are we going to do to clean this up? What we're going to do, start exactly the same way we started before. We're going to use `melt`. We give it the data set, and then we give it the columns that are already variables. ISO2 and year are already variables.

Again, I'm going to rename the fourth variable to `cases`, the cases of TB. Here I'm going to use this `na.rm = TRUE` argument. That's going to drop off all of the missing values, and I'll talk shortly about the consequences of that.

Finally, what I'm going to do is reorder the variables, reorder the data frame so they're in the same order as the columns. I'm arranging my tidy data set by country, by this `variable` column, which we'll see shortly, and then by year. `arrange` is a wrapper around `order` specialized to deal with data frames and allows you to say I want to order the data frame by this column, then by this column, then by that column.

This is what we get. We get country, year, this column called `variable`, and this column called `cases`. I've used `na.rm` to drop out all the missing values.

Missing values are interesting because sometimes you have an explicit missing value that says, hey, there's nothing here, and sometimes you have nothing. I've converted those explicit missing values into implicit missing values. Now I don't have `NA` flags. The data simply isn't there. There's no data for AD in 2004 for males 0 to 4.

Sometimes this is okay. Sometimes it's worth thinking about whether those explicit missings are worth preserving. For this talk, I'm removing them because if I don't, all you see are missing values.

We've made some progress. But we're not quite there yet because now this column has two variables in it. It's got the gender variable and the age variable, and we need to separate those out.

I'm going to use some string processing to do this. I'm going to use `str_sub`, which is the stringr function for subsetting strings. I'm working through this code as I would work through it interactively. At the end, I'm going to assign my values to variables, but whenever I try and do that in practice, I invariably make some mistake and get garbage.

I'm going to start out very simply, making sure I've got the subsetting working correctly. The gender goes from the first character to the first character, and then the age group goes from the second character to the last character. Here the default in `str_sub` is to subset from this character to the last character.

These ranges of ages are not very easy to read. It would be easy to have 25–34. What I'm going to do is construct a lookup table, and here I'm constructing that by constructing a named character vector.

This is a very powerful technique in R. If you need to do a lookup table for a single vector, the best way to do it is with a named vector. I create this named vector which has what the value was before and what I want it to be now, and then I'm going to subset into that variable with the string omitting the first character. That's going to give me a vector that goes from having `514` to `5-14` and so on, and I'm going to replace that unknown age with a missing value. That's how we record missing data in R.

I'm going to save those into variables, creating a new variable called `sex`, a new variable called `age`. `age` is a factor because I know here what the levels are, I know the set of possible values, and I know how they should be ordered. Conveniently, in the way that I've constructed this vector, I can give it the levels as this vector, and that's going to ignore the names and use these values which I've put in the correct order.

Once I've done that, this `variable` variable no longer contains anything I need. I'm going to get rid of that. I'm going to rearrange the columns so that they're in an order that better reflects the design of the data collection.

Generally, I think it's better to start with the variables that in some sense aren't variable. These are the things that are fixed by design of the data collection. We know a priori what the countries are, what the years are, what the sexes are, what the ages are. What we don't know are the number of cases of TB.

When I do this, I end up with this data set: country, year, sex, age, and cases. Now I have nice tidy data. Each variable lives in a column; each row is an observation.

Interestingly, this data came in this format and it also had a map. When you're thinking about the number of the cases of TB, it's also important to know how many people there are. When you think about that, how would you store that information in this format? It's very difficult.

They had two spreadsheets. One spreadsheet had the cases, the other spreadsheet had the number of people in that category. When we have tidy data, it's very natural where we can store that information. We can now have a column that is the count, the population of that category, and if we want to work out the proportion of people with TB, we can divide the cases by the population, a very simple transformation.

## Variables in rows and columns

The final example I'm going to show you, and the most complicated, is when we've got variables in both rows and columns. This data set is some data that's from weather stations. We've got some measurements of meteorological phenomena over time.

Again, that's all I'm going to tell you. I'm going to give you a bit of a hint that `tmin` stands for minimum temperature, `id` is a weather station identifier. One minute: what are the variables in this data set?

Time's up. What are some of the variables in this data set?

We've got max and min.

Those are spread over the rows. That's a little bit weird.

We've got the `id`. We've got the year. We've got the month. We've got the day. A day in each column.

Yeah.

You might argue whether year, month, and day are three separate variables or just one variable. I'm not going to argue with you, but I don't claim that the way that I do things is necessarily the best way. But certainly for your problem, if it makes it easier to put into one variable, that's a good idea. If it makes it easy to keep it as three separate variables, I think that's reasonable too.

Again, you always want to arrange the data in a way that lets you do the least amount of work. Sometimes you know that up front from past experience or many, many painful experiences in the past, and sometimes you have to try it out and discover which way is the most painful.

`id`, `year`, `month`, this weird `day` spread across. Day is interesting because it creates some missing values. We have two classes of missing values here. We have these missing values: the minimum temperature on February 10th is an observation we didn't observe, but if you imagine, we must have a `d31` column out here somewhere, and we must have a missing value for February 31 because that day didn't occur.

There are some subtleties of missing values because here we're using them to capture both things we didn't observe and values we couldn't possibly observe. It's a bit like that zero in the first example. We couldn't possibly have anything other than zero in the pregnant males category.

How are we going to clean this up? We're going to start in exactly the same way as before. We are going to melt the data, giving it the first four variables: `id`, `year`, `month`, and `element`. These are the variables that are already in columns, or now the variables that have been split up over the rows.

Here I've used numeric indices to save space. In practice, whenever I use numeric indices to save space, I always end up regretting it because I come back to it in six months' time and I have no idea what the first four variables were, or even worse, the person who's given me the data has conveniently decided to reorder some of the columns and now my code produces gibberish.

Then I'm going to make one manipulation. I'm going to strip off that `d`. I'm going to replace it with nothing, and then I'm going to convert that into an integer because the day of the month is an integer. Once I've done that, that captures all the information that was previously in that variable. I can get rid of it.

I'm going to make those elements lowercase because personally I always give my variables lowercase names because then I don't have to try and remember whether they're uppercase or lowercase. I think everything in R should be lowercase. Currently my most hated function is `readHTMLTables` in the XML package. I can never remember: is `HTML` all uppercase, is the `T` in `Table` uppercase or lowercase, and is it `Table` or `Tables`? I typically try like six combinations and then I give up and look it up in the documentation.

Everything I do is in lowercase. I'm going to rearrange the columns to put them in what for me is a sensible order and then rearrange the rows to match the columns. That gives me this data set: the station `id`, the `year`, the `month`, the `day`. We've still got this `element` variable. That's what we need to deal with next, and then the `value`.

Does anyone notice anything interesting about the value? It's in Kelvin. 134 Kelvin is probably a little bit cold, especially given that these are in Mexico. There's a missing decimal point.

In fact, this data set that I've given you is already considerably cleaned up from the version that I was confronted with, which was a beautiful fixed-width format. I in fact had to write a program to write the read fixed-width format statement because there are about 200 or 300 variables in this data set, most of which I've discarded for this.

The final step: I need to rotate this variable. I need to get min and max into the columns and this value into the entries. To do that, I'm going to use the `dcast` function out of reshape2 again. Again, the first argument is the data frame, the second argument I'm going to do `... ~` and then the name of the column which has multiple variables in it.

There's lots of other ways you can use `dcast`, but for this purpose of tidying data, this is all you need to know: `... ~` and then the name of the column that contains multiple variable names. Once we do that, we get `id`, `year`, `month`, `day`, `tmax`, and `tmin`. Every variable's in a column, every row's an observation, and we're done.

The two other cases I'm not going to talk about deal with the cases when you have either data about a single type of experimental unit spread over multiple files. This is pretty common when you're dealing with census data or data from the census. In my experience, you'll get like one file for every year or one file for every county. If you're lucky, all of those files will be in the same format and you can read them in easily. If you're unlucky, they will all be in different formats and you'll probably try and hire someone to do it for you.

The other case is when you can have multiple types of data shoehorned into the same table. Again, census data is great for this. There's some lovely 2-gigabyte fixed-width files. The only documentation is an 800-page PDF, and then the rows will either be data about individuals or data about households and they have completely different variables in each row.

Those are the two other cases. I'm not going to talk about them here, not because they're so easy but because I don't have time to go into how awful they are. Yep.

Why are you so averse to having more different levels in one column, like the min and the max, if you're going to do `by` function?

This, depending on what you might want to do with the data, might be a legitimate final form. Here you can argue, I think, that maybe the variable is temperature and then we have minimum and maximum. In this original data set, it could be minimum, maximum, or precipitation.

In this case, when you've got temperature here, this value column makes sense. It's all consistent units. If you've got precipitation in there as well, it starts to not make so much sense.

Again, what a variable is is going to be different for different problems, but typically you can identify that for your problem. If you look at your data and you don't know what variables you have, you've got more serious problems than I can help you with. Yep. Good question.

Can you tell us about how you came up with the naming for the functions `dcast` and `melt`?

Those names, `dcast` and `melt`, come from the first iteration of my thinking about how you do data manipulation or data tidying. This is in some ways the third iteration, and in the first iteration I was thinking about melting in terms of making your data molten in a form that you can then cast into a rigid form that meets your needs for analysis. If I do a `reshape3` package or a tidy data package, they'll probably have somewhat different names. Yep.

Let me talk about that a little bit later. The question is, does this generalize to multidimensional arrays? I think it does. I'll talk about that closer to the end because I think that's an alternative way of thinking about things.

## Tidy tools

Tidy data. I've shown you how to tidy data, but I haven't shown you why you should bother. Really, why you should bother only matters if you have tidy tools, or tools that work with tidy data, that take tidy data as input and return tidy data as output. The basic idea is if your tools always do this, if they always input tidy data and output tidy data, then you never have to mess around restructuring data in the middle of an analysis.

When you're doing a data analysis, what you want to be spending your brain on is understanding the data. You don't want to be spending your thinking time on how do I manage data out of function A into the format that function B accepts. That kicks you out of the zone of analysis, puts you in a different state where you're thinking about how do I mess with this data structure, how do I get this array into the data frame that this function needs. It's generally something that I find to be very frustrating.

What we want are tools like this, the tools that are like Lego blocks. Each individual tool is simple, it's easy to understand, but we can arrange them in a very large number of ways. To me, there are three sets of tools that are key for doing data analysis.

We need tools to transform and manipulate data, so these are things like not only doing Box-Cox transformations on the variables or log transformations, but doing all sorts of aggregations as well.

We need to know how to visualize our data, so the strength of visualization is that it alerts us to the unexpected. It shows us things that we didn't think of previously. But the weakness of visualization is that in some sense it's very slow because a human has to look at it and our time is very valuable.

The complement of visualization tools are modeling tools. Models are fantastic because they tend to be very fast, unless you're Bayesian, but even if they're not that fast, it's generally easier to buy more computers than it is to buy more brains. The strength of models is that they're very fast. Once you've figured out what you're looking for, you can design a model to pick that up in gigabytes or terabytes of data.

The weakness of models, however, is that they never tell you anything that you didn't fundamentally expect. A linear model is never going to say to you, “Hey, you need a nonlinear model,” or “Hey, you've forgotten to put in an interaction.” Models and visualizations are really complementary.

In any real data analysis, you're going to use both, and typically you're going to cycle through these tools multiple times. You might start with a visualization that suggests a simple model. You use that model to transform the data by adding on a column of residuals. You look at those residuals. Once you've removed a strong trend, you can see subtler things that remain.

That leads you to improve the model and so on. In the course of an analysis, you're going to be floating through these tools many times and in all sorts of directions. These arrows are also important. You want as little friction here as possible. You want to be able to move from transformation to visualization without having to think, “What do I need to do to my data?”

What you want are tools that work with the same sort of data, and this is, I've now realized, the philosophy that underlies many of my efforts. For example, the plyr package, which specializes in data transformation, always takes tidy data as input, always returns tidy data as output. The ggplot2 visualization package, which allows you to say, “I want to map this variable in my data to this property of the graphic that I can perceive,” works with tidy data.

Again, pretty much all of the built-in modeling functions in R already work with this style of data. `lm`, `glm`, two of my go-to favorite tools, already work with this, but pretty much any modeling tool in R already works with data in this format. When your data is in this format, you can seamlessly move between different structures.

This arrow over here represents the data that you get, that your client gives you, that comes out of your database, that you've collected already, and you have to do all of this data tidying to get it into a format where you can even start to do data analysis.

When I was a PhD student, I would help a lot of PhD students in other departments complete their PhDs by helping them with the statistics, and I naively thought, “Oh well, the reason why I'm getting all these messy data sets is because these guys are students. I know out in the real world companies have these fantastic databases and data warehouses where all the data is beautiful and clean and they never need to struggle with this.” Boy, was I wrong.

The complement of tidy tools are messy tools. If tidy tools are Legos, then messy tools are Play-Doh. Messy tools aren't necessarily ugly. They can in fact be pretty and attractive and fun, but the problem is you're stuck with what you're given. You can't rearrange them in new ways.

Some of the messy tools in base R—and again, I call them messy, which is fairly pejorative, but they can in fact be very useful. For example, the `table` function is messy because it takes a data frame as input—it doesn't even take a data frame as input, but you can make it take a data frame—and that's going to return an array, not a data frame. The `by` function, which you might hope would allow you to do group-by operations on data frames, gives you a list.

When you look at the coefficients from a linear model, you get a matrix back. The problem with this is that the variable names are stored in the row names of the matrix. That's fine if you have one model, but if you have a thousand models because you've been doing bootstrap resampling and you combine all those coefficients together, because the row names have to be unique, they all end up with annoying prefixes on the end. This is annoying because instead of returning a data frame, a tidy data frame, it returns a matrix and you have to do extra work on that matrix to clean things up afterwards.

There's also a specialized tool in base R, `matplot`, which is for plotting matrices. How many of you have used `matplot` before? `matplot` treats each column in a matrix and it will draw a line representing that column on the plot. It's a tool that's specialized for a certain type of messy input data.

`matplot`'s really good if you've got data on multiple observations all measured at exactly the same time. It doesn't help you at all if you've got measurements at different time points. It always bemused me that in base R there's no way, if you've got longitudinal data, data where you've got measurements at different times, to plot them with a single command. You have to resort to loops.

Again, these tools are specialized, they can be very useful, but in general they hamper composition. Because as soon as you get the output from one of them, you've got to think, “How do I get it into the right format for the input for another one?” That knocks you out of the flow of data analysis and is needlessly frustrating.

## Case study

What I want to do next is to conclude with a case study that shows how all of these pieces fit together, and the one thing I want you to look for in this case study is something you can't see, and that's all of the code where I'm rearranging data from one format to another format. By using the tidy tools, I don't have to think at any point, “How do I get the data into the right format for the next step?”

What I'm going to do is explore this interesting data set from Mexico. It is all mortalities in Mexico in 2008. Originally I wanted to do this for the US. The US has very strict data privacy laws, so it's impossible to get individual-level death data for the United States at the granularity that I wanted to.

Fortunately for me and for us, Mexico doesn't seem to have the same concerns about data privacy, perhaps unfortunately for people in Mexico. You might wonder why death data is potentially something you need to worry about privacy for, but given where someone died and when they died, you can figure out why they died, which potentially—typically not a concern of the person involved, but their family, potentially this is something that could cause embarrassment.

I'm starting with a plot here. It's the leading causes of death on the y-axis. On the x-axis, we have the number of deaths on a log scale. Biggest causes of death: heart attack, diabetes, pulmonary disease, alcoholic liver disease, and so on.

One thing that slightly scared me when I first looked at this data was that the 11th highest cause of death in Mexico is homicide by gunshot. That scared me until I found out what the 11th highest cause of death in the US is, and that's suicide. In Mexico, other people are going to kill you, but in America you're going to kill yourself, so not really sure where you're worse off.

But for the purpose of this case study, I'm going to explore this graph in some detail. Here I have the hour of death on the x-axis and the number of deaths on the y-axis. Here we're looking at how many people died during each hour of the day. We have a fairly, I think, well-known pattern here.

People wake up and then they die, like after the day, but generally fewer people die at night than during the day. What I wanted to do is find causes of death that didn't fit this pattern.

What I'm going to do is start off by counting the deaths by cause of death and by hour of death, and then I'm going to subset that data to remove the missing hours of death. If I don't know what hour they died, I have no information for this analysis. Then I'm going to join on this codes data frame.

Originally this cause of death, COD, is a code like BR15 or X37, not very human-friendly. The codes data frame matches that code up with a human-readable cause of death. The `join` function, it's a plyr function. It's very similar to `merge` in base R, but I've tried to borrow more from the idea of SQL joins rather than whatever it is `merge` borrows from.

Next I'm going to use `ddply`, another plyr function. `ddply` is a group-by operator for data frames, and the `dd` means it takes a data frame as input and returns a data frame as output. I'm going to take this data frame, I'm going to break it down by cause of death, and then for each cause of death, I'm going to transform it by adding a new column called proportion, where that proportion is the frequency divided by the total frequency. That's a proportion.

That's going to give me these columns here. I have the cause of death A01, the hour of death, my human-readable disease name, typhoid and paratyphoid fever, the frequency, and the proportion. This is saying 6% of people who died of typhoid died at 1:00 a.m., 2% died at 2:00 a.m., 8% died at 3:00 a.m., and so on. You can see we have an implicit missing here, right? 0% died at 4:00 a.m.

Those are the first four columns. Remember what I'm trying to do is find diseases that are different to this pattern. I need to capture that pattern. I'm going to take those counts by hour of death and cause of death. I'm going to break it down by hour of death this time, and I'm going to summarize it by summing up all the frequencies.

This is going to give me a data frame which has 24 rows. Each row has how many people died on that day. Then I'm going to do the transformation. Slightly confusingly, I've used the plyr version of `transform`, which is called `mutate`, does exactly the same thing, creating a new column, the overall proportion, which is the overall frequency divided by the total number of deaths, and then I'm going to join those two tables together.

That gets me that. They added on two new columns, one column which is the overall frequency, one column which is the overall proportion. That's saying overall causes of death, 20,000 people died at 1:00 a.m., and that is 4% of the total deaths.

What I'm going to do next is I need some way of saying how different is this column from this column? I'm interested in the diseases that are very far away. I'm going to calculate that. I'm going to use a mean squared error, mean squared difference. I'm going to take the proportion minus the overall proportion, square that, and then take the average of that.

That's going to give me a distance measurement. How far away from the overall pattern is this disease? Then I know that the number of people dying of that disease is going to be really important, because if there's only a few people, I'm going to expect this number to be very variable. I'm going to want to do something to control that.

I'm also going to capture the number of people who died of that disease. Then I'm going to throw out all diseases that didn't have more than 50 people. I figured, if there's only about two deaths an hour, I'm going to have very little power to detect any difference from the overall pattern. I'm not even going to worry about looking at those guys.

Then I'm going to plot them using ggplot and saying put the number of deaths on the x-axis, this distance metric on the y-axis, and take both of those variables from this deviations dataset. That gives me this plot. Number of deaths on the x-axis, the distance on the y-axis, and each of these points represents a cause of death.

What can you see in this plot? Probably not a whole lot, right? Apart from that when we have very small numbers of deaths, we have very high deviations. When we have very large numbers of deaths, we have very low deviations. Not exactly very interesting.

What I'm going to do, and I'll come back to that code, is modify the plot to put both axes on a log scale. Now the pattern becomes much more clear. On the log scale, I have a linear decrease as the number of deaths goes down in my distance metric.

It took me a little while to figure out why this is the case, but if you think about an extreme disease that 90% of the people died from, then the people who died from that disease, they're going to be 90% of the overall pattern, and so the distance between that pattern and the overall pattern's going to be very small because it's only being counted in two places.

But what am I looking for here? What are the diseases that I'm interested in? These outliers, right? I'm looking for outliers that are above the majority of points. These are the points that, relative to the average variation for diseases with that many people, these guys are much, much higher. We'll come back to those in a second.

I wanted to quickly talk about the code that I used to produce that. I'm going to take that same plot I had before. I'm going to add on a layer which is a smooth trend. I'm going to use a robust linear model. Here I'm going to worry about those outliers. I don't want those outliers to affect my model fits.

I'm going to use the RLM, the robust linear model. I'm not going to display standard errors here. I'm going to add on two variables that are defined elsewhere, `xlog10` and `ylog10`. These represent log x and y axes.

One of the things that's unusual about ggplot2 is you create plots by assembling different pieces, and you can have saved those pieces in R objects. Here we're taking an existing plot, we're modifying it by changing the scales from linear scales to log scales, and here is the code that I used to create those scales. By and large, the most important thing here, I'm saying I want to use a scale on the x-axis that's log 10 transformed.

Then, as with any graphic, 90% of the work is making it look attractive. Here I've created some nice breaks, nice labels, and nice intermediate lines, which gives me this plot.

What I'm interested in: these points. If I had some fantastic geometric intuition, I could probably come up with an expression in R which would allow me to select those guys. I don't have that. What I'm going to do is do a transformation of the data. I'm going to explicitly fit this robust linear model, trying to predict the log distance based on the number of people, and then look at the residuals from that model.

Then I'm going to plot that. Keep `n` on the x-axis. I'm going to put the residuals on the y-axis. I'm going to add a horizontal line. You'll see why I did that shortly. Add on a layer of points, one point for each cause of death. Then again I'm going to reuse that code I used to put in a log x-axis.

When I do that, roughly by eye, I pick out these points up here, the points above 1.5, as being unusually high. Here I'm doing an exploratory analysis. I'm saying these guys look pretty different. Maybe I might want to come back later on and move that slider down and see if these guys are unusual as well. But at least this is the first pass that I'm going to look at.

Then I'm going to take a subset. These are the unusual guys with the residual that's bigger than 1.5. These are the ones I want to explore in more detail.

This data frame has one observation per cause of death, one row per cause of death. If I'm going to explore the causes of death, I need to match that back up with my original dataset, which had one row for each hour for each cause of death. I'm going to use the `match_df` function. This is like `join`, but instead of adding more columns, it ensures that you have the rows in this guy match the rows in this guy.

I'm also going to break this up into big diseases and small diseases. We'll see why that is shortly. But the big diseases are going to have less variation than the small diseases.

It's going to help to put them on separate plots so the variation in the small diseases doesn't drown out the variation in the big diseases. Then I'm going to plot that again: hour of death on the x-axis, proportion of deaths on the y-axis.

I'm having two layers of lines. One line is going to be unique for each disease. Then this other line, I'm overriding some of the default settings to say I want to use the overall data. I want to be able to compare, for each disease, the pattern for this disease—that's this line—with the overall pattern—that's this line.

Then I'm going to facet it and I'm going to break it up so I get a separate plot for each of the different diseases. When I do that, I get this plot. Again on the x-axis, hour of death. On the y-axis, the proportion of deaths. The gray line, the overall pattern. The black line, the individual pattern for that disease.

Any commonalities in these causes of death? We've got homicides, basically shootings and stabbings. Shootings and stabbings, they're less frequent during the day, more frequent at night.

Accidents. We've got traffic accidents. Traffic, traffic, traffic, all three types. They seem to have peaks around rush hours.

We have electrocution. Strangely enough, most people don't electrocute themselves while asleep. Then we have drowning, and that mostly occurs in the afternoon with people swimming.

I certainly don't claim we've revolutionized our understanding of mortality in Mexico, but I think we have legitimately found some causes of death that have unusual patterns. It so happens that none of these are diseases, but this is interesting.

These are all the causes of death with more than 350 deaths in total. You can look at this scale. The scale's about up to 10% of people dying in one hour. When we look at the smaller group, that scale goes up to about 25% of people in that group.

We see lightning in the afternoon again, aircraft deaths. You can see these guys look pretty discrete. There probably aren't that many diseases here, but we still picked that up as being pretty different from the overall pattern.

This bus accident's interesting. We have this huge spike at 4:00 a.m. in the morning. I suspect that's not because buses are particularly dangerous at 4:00 a.m. in the morning, but because when something bad happens to a bus, it happens to a lot of people at once. My suspicion is that this reflects one really bad bus accident. That's enough to bring up this cause of death as having an unusual pattern.

Drowning again, lightning, and sudden infant death syndrome. Again, I'm not entirely sure whether these times of death are the time death was discovered or the time death actually occurred, but certainly that matches up with what happens with sudden infant death syndrome. Typically the mother discovers the child in the morning.

Again, the main thing to focus on here is what you didn't see. I've spent no code rearranging data in any way. I've spent code transforming it. I've spent code visualizing it and modeling it. But at no point did I ever have to think, “How do I get my data into the right format for this function?”

That's what I think you want to strive for in a data analysis workflow: a workflow where you focus on the data and the problems that you're interested in asking, not in all of this tedious busywork getting the data from one format to another.

In conclusion, personally I've found this framework really helpful for myself. I've found it helpful for teaching. A lot of the motivation for this work was that I like to use real data in my class and I like to give students the opportunities to get data that they're interested in. But if they get data that they're interested in, it's never in the right format. So they need to learn how to clean it up.

Previously, I could look at a dataset and say you need to do this, this, and that to make it nice and tidy, but I couldn't put into words what I was thinking. So I found this framework helpful for making that concrete, and it seems in my experience to help the students understand what's going on.

I think it also provides a useful framework for critiquing functions in R. It certainly helped me understand functions that have bugged me for a long time, like `table` and `coef`, why those are frustrating to work with. I've also been a little surprised at how few tools you need to work with for a very wide range of situations.

The other thing I'm interested in thinking about is, is there some tie with how the way we arrange our data suggests that we should think about the problem statistically? I mentioned that earlier with the idea of where is the variable: T-min and T-max, or do we have a minimum and maximum measurement of temperature?

Certainly, some methods like multivariate models use matrices, and then with multivariate models it's often useful to put things other than variables in the columns of those matrices. You might want to put individuals or years or do clustering on things other than the variables.

I also have a little example where you can think of a paired t-test. If you store your data one way, you might think to use a paired t-test. If you store your data another way, it suggests that you should use a mixed effects model.

I don't think I'll go through this code, but rearranging the data, switching it from one format to another, leads you to think about the data in different ways, whether you use a paired t-test or some more complicated model. Even when it generalizes to more data, does it lead you to think about MANOVAs or more complicated types of mixed effects models?

If you're interested in reading more about tidy data, I have about a 20-page paper that's in the process of being submitted to *The American Statistician*, where you can go to read about this, read about the other two types of data, and get a slightly less rapid-fire pace. You can also get a copy of this presentation online. Thank you.
