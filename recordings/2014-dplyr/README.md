# dplyr

Good afternoon. Today I want to talk about dplyr, which is a package that I've been working on to make it easier to do data manipulation tasks. I wanted to frame this talk about why should you use dplyr or why did I write dplyr and what are the interesting things.

![Overlapping circles show thinking and precise description on the cognitive side; a person passing in front obscures part of the diagram.](images/00026.jpg)

A diagram introduces data analysis bottlenecks.

One of the things that drove the development of dplyr is thinking about what are the bottlenecks in the data analysis. I think there are two main categories of bottleneck. First of all, you have this cognitive side. You've got to think about what you want to do.

![A Venn diagram places “Think it” on the cognitive side and “Do it” on the computational side, with “Describe it (precisely)” in the overlap.](images/00032.jpg)

Cognitive and computational bottlenecks.

Once you've thought about it, you need to describe it precisely. In other words, you have to program that. You have to tell the computer what to do. Then finally, the computer has to go away and do it.

We've got this cognitive bottleneck and we've got this computational bottleneck. Most of the time I'm most interested in this cognitive bottleneck because I think, by and large, for most problems you spend more time thinking about it than you do computing. But as the size of your data gets bigger, the computational side, the computation time, gets bigger too, and that can become a problem.

When we're talking about dplyr, I want to talk first about this thinking side, then we'll talk about the describing side, and then finally the doing side. The way that dplyr makes it easier to think about data manipulation is by telling you, in my humble opinion, what you want to do when you are manipulating datasets. My claim is that if you use these five verbs, this allows you to solve the vast majority of data analysis challenges.

![The slide lists filter for matching rows, select for choosing columns, arrange for reordering rows, mutate for adding variables, and summarise for reducing variables to values.](images/00091.jpg)

Five dplyr verbs.

The five verbs are filtering when you're selecting rows based on criteria, selecting when you're pulling out a subset of the columns to look at, arrange when you change the order of the rows, mutate when you add new columns which are functions of existing columns, and finally summarise. My claim, for which I have absolutely no supporting data, is that if you combine these five verbs with the `group_by` operator, then this allows you to solve a very large set of data analysis challenges.

Of course, when you're doing a data analysis, you're typically not just working with a single data frame; you're often working with multiple data frames. To go along with these verbs that work on a table at a time, we also have verbs that allow you to combine multiple tables. These are the joins of SQL. If you've ever worked with SQL at all, you've probably heard of left joins and inner joins, and these are implemented by the `merge` function in base R.

![The slide lists left join as all X plus matching Y, inner join as matching X and Y, semi-join as X rows with a match in Y, and anti-join as X rows without a match in Y.](images/00146.jpg)

Four types of joins

Two other types of joins that I've explicitly read about and I think are particularly interesting are the semi-join and the anti-join. If you have the inner join and the left join, they're going to add new columns. The semi-join and the anti-join don't change the columns; they select either, for the semi-join, all the rows in X that match Y, or the rows in X that don't match Y. These are really useful when you're matching together datasets and you want to find out which rows don't match, which days do not have weather data.

## Profound impacts

In the development of dplyr, and in the development of all the packages I'm working on currently, there have been three things that have very profoundly impacted the way that I build tools for data analysis. The first one of these is the pipe operator. How many of you have seen this already in some form? The second is writing this Advanced R programming book, and then the third is Rcpp.

![The symbol %>% fills the slide, introducing the first influence on dplyr’s design.](images/00223.jpg)

The pipe operator

## Pipelines

I want to talk about how these have profoundly impacted the design of dplyr. The first one is this `%>%` operator, this pipeline that comes from the magrittr package, although it turns out that at this moment in time many, many people have been thinking about pipelines, and there are a number of other packages that implement rather similar operators. The goal of this pipeline operator is to make it easy to get out of your head what you're thinking you want to do and turn it into a precise description, a program that the computer can understand.

![A Venn diagram places “Describe it (precisely)” at the overlap between the cognitive task “Think it” and the computational task “Do it.”](images/00260.jpg)

From thinking to computing

The pipe operator allows you to write code like this. Before I describe what it does, the easiest way to read this is to read it as this: we start with the flights data, then we filter it to remove all the rows which have a missing value of departure delay, then we group it by date and hour, then we summarise it to compute the average delay and the number of observations in each group, then we filter it to remove all of the groups that are too small and we expect that the variation in the mean might be too high.

![Code pipes flights through filtering, grouping by date and hour, and summarising mean departure delay and count, then retains groups with more than 10 observations.](images/00288.jpg)

A dplyr pipeline for flight delays

If we don't have the pipe operator, we have to write the function something like this. dplyr uses a very functional interface, so nothing modifies in place; everything takes a data frame as input and returns a data frame as output. Without the pipe operator, you have to write code like this.

![The same operations are nested inside one another: flights and the first filter appear deepest, while the final filter and its n > 10 argument are separated by the intervening code.](images/00314.jpg)

Flight-delay calculation without pipes

You can read this, but you've got to read it inside out: flights, filter, group by, summarise, filter. Then for these outermost things, the important arguments are rather far away. What this pipe operator does is it takes the left-hand side and inserts it into the first argument on the right-hand side. It's doing this from a lexical transformation.

![The code filters out missing departure delays, groups flights by date and hour, calculates mean delay and count, then keeps groups with more than 10 flights.](images/00337.jpg)

A dplyr pipeline calculates hourly flight delays.

There's a number of things that this is similar to, like method chaining in JavaScript, or if you've ever used Haskell, this is like the arrow notation for monads. But the idea is to take something that's very functional—but if you have a functional interface, you have to read it from inside out—and allows you to write as a series of imperative statements: do this, do that, do something else, whereas behind the scenes dplyr might be doing something much more complicated. It's cool.

![The slide says pipelines make data-analysis languages easier to build and compares them to method chaining in JavaScript or Python. It notes that functions can participate when their output matches the type of their first input.](images/00350.jpg)

Slide on implications of piping.

One thing to think about this is that any function can take advantage of this piping syntax. All it needs to do is have the same type of the first argument as it does of the thing that it returns. I'm working on a sequence of updates to my packages: tidyr, which is an update to reshape2 which makes it easy to tidy data; dplyr, which I'm talking about now; and ggplot2 for visualization. All of these packages use the piping operator; they're designed around this function composition interface, which makes it very easy to string together multiple operations to do a real data analysis.

![An arrow leads from Tidy, labeled tidyr, to Transform, labeled dplyr. Transform is also linked to visualization and modeling, whose labels are partly cropped.](images/00389.jpg)

A diagram of data-analysis operations.

## Rcpp

The next thing that's had a profound impact on the way that I write tools is Rcpp, and the main impact that's had on dplyr is that when you're doing the computation, it's rather fast. Rcpp makes it very easy to write high-performance code in C++, and I strongly encourage you, even if you think writing C++ code sounds like an absolute nightmare. It is not that hard to learn. I think you can learn the basics of what you need to be useful in maybe a week.

![A Venn diagram places “Describe it (precisely)” between the cognitive task “Think it” and the computational task “Do it (fast).”](images/00420.jpg)

Cognitive and computational work

![The slide says Rcpp helps connect high-performance code to R, and that dplyr uses it to achieve performance competitive with data.table.](images/00438.jpg)

Implications of Rcpp for dplyr

With the help of Romain François and a lot of the code in dplyr, we can make it really fast, and it's much, much faster than plyr and roughly competitive with data.table. But by and large, dplyr will always be a little slower than data.table due to some fundamental differences in opinion. But by and large, I think that the performance is comparable.

![Three code examples use dplyr, plyr, and data.table to calculate each player's mean at-bats and number of records.](images/00470.jpg)

Code for a performance benchmark

Here's a very simple example. We group a data frame by players and we compute the mean at-bat score and the number of observations. We can do that with dplyr, plyr, or data.table.

![The dplyr example groups by playerID and summarizes mean AB and the number of observations; the plyr and data.table examples perform the same calculation.](images/00477.jpg)

Grouping and summarizing batting data

If you do some timings, plyr took like 6,500 milliseconds, really slow. Base R is a lot faster, 300 milliseconds. dplyr about 40 milliseconds and then data.table 20 milliseconds. data.table is like twice as fast relatively, but it's only 20 milliseconds for this dataset.

## NSE

The final thing that's had a profound impact is writing this Advanced R book because it forced me to understand aspects of R code that I've dabbled my toes in, but never deeply understood before. One of those things is non-standard evaluation. Non-standard evaluation is one of the things that I think profoundly makes R. It makes R different to other programming languages because its goal—this is what makes R, I think, a fantastic platform for doing data analysis, not just a great programming language.

Non-standard evaluation is something that functions like `lm` and `subset` and `transform` do. Whenever you type the name of a variable and a function interprets it in a different way than just retrieving the value of that variable from the current environment, that's non-standard evaluation.

The main consequence of me getting a better understanding of non-standard evaluation is that it allows dplyr to also talk very easily to remote databases or remote tables stored in SQL databases. For example, when you write a sequence of operations in dplyr, the thing that you're transforming, this flights dataset, might not be a local data frame; that might in fact be a remote database table. When you do that, dplyr will generate the SQL that you need to perform the equivalent query.

![The pipeline filters flights, groups them by date and hour, calculates mean departure delay and counts, then retains groups with more than 10 observations. The generated SQL uses a nested query to perform the equivalent operations.](images/00585.jpg)

A dplyr pipeline and its SQL translation.

If you're familiar with SQL, you'll look at a few things here and it's probably not how you would write SQL, and maybe there's an extra nested subquery here. dplyr isn't guaranteed to make the most efficient SQL query in the world, but what it does allow you to do is think in R, and it will translate your code to SQL. I think that writing R code and writing SQL code is challenging not because R and SQL are so different, but because they're so similar, but there's a few frustrating things.

For example, in SQL, or at least in this dialect of SQL, you should quote all of your variable names so SQL knows those are variable names. That allows you to use variable names that to SQL are special, like `select` or `from`.

![The outputs quote column names and translate R’s 1 and 1L to SQL’s 1.0 and 1, respectively. Destination comparisons are translated using OR and IN.](images/00639.jpg)

Examples of translating R expressions to SQL.

This is another important difference: in R, a literal `1` is a floating-point number. In SQL, if you want a floating-point one, you have to put a `.0` after it. In R, if you want an integer one, of course, you put a capital `L` after it because capital `L` obviously stands for integer, whereas in SQL you can write a literal `1`.

There's other little things, right? Like in a string in R you can use either single quotes or double quotes. In SQL you must use single quotes. Double bar becomes `||`, double equals becomes single equals, and so on.

You can imagine, even if you haven't written SQL code before, writing some R code or writing some SQL code is going to be really frustrating because you keep forgetting all these little differences. I have a similar problem when switching between R and C++. It's like, am I supposed to put a semicolon at the end of this line or not? Pretty tough.

dplyr is available from CRAN now. It is much, much faster than plyr. I think it provides a really useful set of verbs that help constrain the problem when you're doing a data manipulation, rather than looking through the thousands of possible R functions.

When you're tackling a data analysis problem, I believe that most of the time you can solve it with these verbs or some combination of those verbs. It constrains the problem, which makes it easy to think about it. The pipeline makes it easier to describe it computationally, and then we've done a lot of work behind the scenes to do it as efficiently as possible.

## Where next?

Where's dplyr going next? The next version will have more remote data sources. Currently you can talk to MySQL and Postgres and SQLite and Google BigQuery and MonetDB, and there's some pull requests for Oracle and Impala and SQL Server and a few others.

![The slide lists more remote data sources, more disciplined non-standard evaluation, easier self joins, and bug fixes.](images/00757.jpg)

Plans for dplyr 0.3 and beyond.

I think I said that the book has been really transformative to helping me understand how to do non-standard evaluation. I don't think dplyr does non-standard evaluation correctly currently, so the next version will also do that. The other thing I think that's really important with non-standard evaluation is that every function that does non-standard evaluation has to provide an escape hatch that does regular evaluation.

That's because functions that do non-standard evaluation are great for working interactively at the console. They're a little bit magical, they save you time, and if something goes wrong, you see it right away because you're interacting with the data. That's the opposite of what you want when you're programming. When you're programming, you want to be explicit, you want to spend a little bit more time up front to spell out exactly what you expect.

In the future version of dplyr we'll have two versions of every function, one that is suitable for interactive use and one that is suitable for programming. There's some other little things like making it easy to do self-joins, and there's lots and lots of bug fixes. I'm currently unfortunately doing too much traveling, but hopefully in the next couple of months dplyr 0.3 will be up on CRAN. Thank you.

Questions?

## Q&A

**Audience:** Am I right in thinking that you can use dplyr on data.table objects? And if so, is there any advantage to doing that, or is it just that they work as if they were a data frame?

**Hadley:** You can. One of the other data sources that dplyr supports is using data.table objects directly. There is no advantage to that because unfortunately I've not done a good job of writing that source, and so it tends to make data.table slower than both raw data.table or using raw data frames, so it's not something that I currently recommend.

**Audience:** I've got another one then. What about different varieties of SQL? If we're talking to SQL Server or Postgres or Oracle, are there any potential problems there?

**Hadley:** The question was about different varieties of SQL, and as far as I can tell, the rule is when you create a new database, you must develop a new way of quoting variables and quoting strings. I think no database is terribly consistent.

One of the things that's frustrating about SQL is although there is this ANSI SQL standard, that standard is closed. If you want to read it, it costs like $3,000 to buy, so there's a lot of variation in implementation and dplyr tries to paper over that as much as possible, but there's more detail available in the dplyr vignette, which I should mention. If you want to find out more, you can Google for it. The vignette describes in a bit more detail how the database connection works and how the SQL translation works, but yes, SQL variations are a huge pain.

**Audience:** When you're connecting to a remote database source, are you using the RJDBC interface or do you have a native interface?

**Hadley:** The question is what connection is used for remote databases. Currently I'm using the individual database packages, so RPostgreSQL, RMySQL, RSQLite, and so on. There's not currently any support for RJDBC because it doesn't use the standard DBI database interface that every other database package does.

I guess I'll interpret your question broadly as far as how dplyr fits in with plyr. plyr solved a somewhat different set of problems. We're thinking about if you have all these different types of data inputs like lists and data frames and arrays and different types of outputs, what do you do?

dplyr implements a very small subset of plyr, which is `ddply`, `ldply`, and `dlply`. My feeling is now if you're using those bits of plyr, you're better off switching to dplyr, and in fact it's basically a cost-free translation because dplyr is so much faster than plyr. If you start a plyr job running and it takes more than five minutes, you should start learning dplyr and run that instead.

Okay, thank you.
