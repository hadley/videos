# dplyr

Okay, so good afternoon. Today I want to talk about dplyr, which is a package that I've been working on to make it easier to do data manipulation tasks. I kind of wanted to frame this talk about why should you use dplyr or why did I write dplyr and what are the interesting things.

One of the things that drove the development of dplyr is kind of thinking about what are the bottlenecks in the data analysis. And I think there really are two main categories of bottleneck. First of all, you have this cognitive side. You've got to think about what you want to do.

Once you've thought about it, you need to describe it precisely. In other words, you have to program that. You have to tell the computer what to do. And then finally, the computer has to go away and do it.

So we've got this cognitive bottleneck and we've got this computational bottleneck. Now, most of the time I'm most interested in this cognitive bottleneck because I think, by and large, for most problems you spend more time thinking about it than you do computing. But as the size of your data gets bigger, the computational side, the computation time, gets bigger too, and that can become a problem.

So when we're talking about dplyr, I want to talk first about this thinking side, then we'll talk about the describing side, and then finally the doing side. The way that dplyr makes it easier to think about data manipulation is by telling you, in my humble opinion, what you want to do when you are manipulating datasets. So my claim is that if you use these five verbs, this allows you to solve the vast majority of data analysis challenges.

The five verbs are filtering when you're selecting rows based on criteria, selecting when you're pulling out a subset of the columns to look at, arrange when you change the order of the rows, mutate when you add new columns which are functions of existing columns, and finally summarise. And my claim, for which I have absolutely no supporting data, is that if you combine these five verbs with the `group_by` operator, then this allows you to solve a very large set of data analysis challenges.

Now, of course, when you're doing a data analysis, you're typically not just working with a single data frame; you're often working with multiple data frames. So to go along with these verbs that work on a table at a time, we also have verbs that allow you to combine multiple tables. These basically are the joins of SQL. If you've ever worked with SQL at all, you've probably heard of left joins and inner joins, and these are basically implemented by the `merge` function in base R.

Two other types of joins that I've explicitly read about and I think are particularly interesting are the semi-join and the anti-join. So if you have the inner join and the left join, they're going to add new columns. The semi-join and the anti-join don't change the columns; they select either, for the semi-join, all the rows in X that match Y, or the rows in X that don't match Y. These are really, really useful when you're matching together datasets and you want to find out which rows don't match, which days do not have weather data.

Now, in the development of dplyr, and in the development of all the packages I'm working on currently, there have been three things that have very profoundly impacted the way that I build tools for data analysis. The first one of these is the pipe operator. How many of you have seen this already in some form? Okay. The second is writing this Advanced R programming book, and then the third is Rcpp.

So I want to talk a little bit about how these have really profoundly impacted the design of dplyr. The first one is this `%>%` operator, this pipeline that comes from the magrittr package, although it turns out that at this moment in time many, many people have been thinking about pipelines, and there are a number of other packages that implement rather similar operators. The goal of this pipeline operator is to make it easy to get out of your head what you're thinking you want to do and turn it into a precise description, a program that the computer can understand.

And the pipe operator basically allows you to write code like this. Before I describe what it does, the easiest way to read this is to read it as this: we start with the flights data, then we filter it to remove all the rows which have a missing value of departure delay, then we group it by date and hour, then we summarise it to compute the average delay and the number of observations in each group, then we filter it to remove all of the groups that are too small and we expect that the variation in the mean might be too high.

Now, if we don't have the pipe operator, we have to write the function something like this. dplyr uses a very functional interface, so nothing modifies in place; everything takes a data frame as input and returns a data frame as output. So without the pipe operator, you have to write code like this.

You can read this, but you've got to read it inside out: flights, filter, group by, summarise, filter. And then for these outermost things, the important arguments are rather far away. So what this pipe operator does is it basically takes the left-hand side and inserts it into the first argument on the right-hand side. So it's doing this from a lexical transformation.

There's a number of things that this is similar to, like method chaining in JavaScript, or if you've ever used Haskell, this is like the arrow notation for monads. But the idea is to take something that's very functional—but if you have a functional interface, you have to read it from inside out—and allows you to basically write as a series of imperative statements: do this, do that, do something else, whereas behind the scenes dplyr might be doing something much more complicated. It's cool.

One thing to think about this is that any function can take advantage of this piping syntax. All it needs to do is have the same type of the first argument as it does of the thing that it returns. And I'm working on a sequence of updates to my packages: tidyr, which is an update to reshape2 which makes it easy to tidy data; dplyr, which I'm talking about now; and ggplot2 for visualization. All of these packages use the piping operator; they're designed around this function composition interface, which makes it very, very easy to string together multiple operations to do a real data analysis.

The next thing that's had a profound impact on the way that I write tools is Rcpp, and the main impact that's had on dplyr is that when you're actually doing the computation, it's actually rather fast. So Rcpp makes it very, very easy to write high-performance code in C++, and I strongly encourage you, even if you think writing C++ code sounds like an absolute nightmare. It is not that hard to learn. I think you can learn the basics of what you need to be useful in maybe a week.

Now, with the help of Romain François and a lot of the code in dplyr, we can make it really, really fast, and it's much, much, much, much, much faster than plyr and roughly competitive with data.table. But by and large, dplyr will always be a little slower than data.table due to some fundamental differences in opinion. But by and large, I think that the performance is comparable.

So here's just a very simple example. We're taking a data frame of about—we group it by players and we compute the mean at-bat score and the number of observations. We can do that with dplyr, plyr, or data.table.

If you do some timings, well, plyr took like 6,500 milliseconds, really, really slow. Base R is a lot faster, 300 milliseconds. dplyr about 40 milliseconds and then data.table 20 milliseconds. So data.table is like twice as fast relatively, but it's only 20 milliseconds for this dataset.

So the final thing that's had a really profound impact is writing this Advanced R book because it forced me to understand aspects of R code that I've dabbled my toes in, but never really deeply understood before. And one of those things is non-standard evaluation. So non-standard evaluation is one of the things that I think profoundly makes R. It makes R different to other programming languages because its goal—this is what makes R, I think, a really fantastic platform for doing data analysis, not just a great programming language.

So non-standard evaluation is something that functions like `lm` and `subset` and `transform` do. Whenever you type the name of a variable and a function interprets it in a different way than just retrieving the value of that variable from the current environment, that's non-standard evaluation.

And the main consequence of me getting a better understanding of non-standard evaluation is that it allows dplyr to also talk very easily to remote databases or remote tables stored in SQL databases. And so, for example, when you write a sequence of operations in dplyr, the thing that you're transforming, this flights dataset, might not be a local data frame; that might in fact be a remote database table. And when you do that, dplyr will generate the SQL that you need to perform the equivalent query.

Now, if you're familiar with SQL, you'll look at a few things here and it's probably not how you would write SQL, and maybe there's sort of an extra nested subquery here. So dplyr isn't guaranteed to make the most efficient SQL query in the world, but what it does allow you to do is think in R, and it will translate your code to SQL. And I think that writing R code and writing SQL code is really challenging not because R and SQL are so different, but because they're so similar, but there's a few really frustrating things.

So, for example, in SQL, or at least in this dialect of SQL, you really should quote all of your variable names so SQL knows those are variable names. That allows you to use variable names that to SQL are special, like `select` or `from`.

This is another important difference: in R, a literal `1` is a floating-point number. In SQL, if you want a floating-point one, you have to put a `.0` after it. In R, if you want an integer one, of course, you put a capital `L` after it because capital `L` obviously stands for integer, whereas in SQL you can just write a literal `1`.

There's other little things, right? Like in a string in R you can use either single quotes or double quotes. In SQL you must use single quotes. Double bar becomes `||`, double equals becomes single equals, and so on.

So you can imagine, even if you haven't written SQL code before, writing some R code or writing some SQL code is going to be really, really frustrating because you keep forgetting all these little differences. So I have kind of a similar problem when switching between R and C++. It's like, am I supposed to put a semicolon at the end of this line or not? So, pretty tough.

So dplyr is available from CRAN now. It is much, much faster than plyr. I think it provides a really useful set of verbs that help constrain the problem when you're doing a data manipulation, rather than looking through the tens of thousands of possible functions, thousands of possible R functions.

When you're tackling a data analysis problem, I believe that most of the time you can solve it with these verbs or some combination of those verbs. So it constrains the problem, which makes it easy to think about it. The pipeline makes it easier to describe it computationally, and then we've done a lot of work behind the scenes to actually do it as efficiently as possible.

So where's dplyr going next? The next version will have more remote data sources. Currently you can talk to MySQL and Postgres and SQLite and Google BigQuery and MonetDB, and there's some pull requests for Oracle and Impala and SQL Server and a few others.

I think I kind of said that the book has been really transformative to helping me understand how to do non-standard evaluation. I don't think dplyr does non-standard evaluation correctly currently, so the next version will also do that. And the other thing I think that's really important with non-standard evaluation is that every function that does non-standard evaluation has to provide an escape hatch that does regular evaluation.

And that's because functions that do non-standard evaluation are great for working interactively at the console. They're a little bit magical, they save you time, and if something goes wrong, you see it right away because you're interacting with the data. That's the opposite of what you want when you're programming. When you're programming, you want to be explicit, you want to spend a little bit more time up front to spell out exactly what you expect.

And so in the future version of dplyr we'll have two versions of every function, one that is suitable for interactive use and one that is suitable for programming. There's some other little things like making it easy to do self-joins, and there's lots and lots of bug fixes. And I'm currently unfortunately doing too much traveling, but hopefully in the next couple of months dplyr 0.3 will be up on CRAN. Thank you.

Questions?

Am I right in thinking that you can use dplyr on data.table objects? And if so, is there any advantage to doing that, or is it just that they work as if they were a data frame?

So you can. One of the other data sources that dplyr supports is using data.table objects directly. There is basically no advantage to that because unfortunately I've not done a good job of writing that source, and so it tends to make data.table slower than both raw data.table or using raw data frames, so it's not something that I currently recommend.

I've got another one then. What about different varieties of SQL? If we're talking to SQL Server or Postgres or Oracle, are there any potential problems there?

So the question was about different varieties of SQL, and basically as far as I can tell, the rule is when you create a new database, you must develop a new way of quoting variables and quoting strings. So I think no database is terribly consistent.

One of the things that's really frustrating about SQL is although there is this ANSI SQL standard, that standard is closed. If you want to read it, it costs like $3,000 to buy, so there's a lot of variation in implementation and dplyr kind of tries to paper over that as much as possible, but there's more detail available in the dplyr vignette, which I should mention. If you want to find out more, you can just Google for it. The vignette describes in a bit more detail how the database connection works and how the SQL translation works, but yes, SQL variations are a huge, huge, huge pain.

When you're connecting to a remote database source, are you using the RJDBC interface or do you have a native interface?

The question is what connection is used for remote databases. Currently I'm using the individual database packages, so RPostgreSQL, RMySQL, RSQLite, and so on. There's not currently any support for RJDBC because it doesn't use the standard DBI database interface that every other database package does.

So I guess I'll interpret your question broadly as far as how dplyr kind of fits in with plyr. plyr sort of solved a somewhat different set of problems. We're sort of thinking about if you have all these different types of data inputs like lists and data frames and arrays and different types of outputs, what do you do?

And so dplyr really just implements a very, very small subset of plyr, which is basically `ddply`, `ldply`, and `dlply`. My feeling is now if you're using those bits of plyr, you're better off switching to dplyr, and in fact it's basically a cost-free translation because dplyr is so much faster than plyr. Basically if you start a plyr job running and it takes more than five minutes, you should just start learning dplyr and run that instead.

Okay, thank you.
