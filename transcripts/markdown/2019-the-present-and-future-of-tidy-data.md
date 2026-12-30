# The present and future of tidy data

Good evening, everyone. Welcome to the April meeting of the New South Wales branch society, a branch of the Statistical Society of Australia. We're a bit late for our April meeting because we had such a great speaker to bring to you all the way from Houston, Texas, y'all.

Hadley Wickham is—well, I asked him if he wanted me to read out his bio, and he said read as little as possible. So, Hadley Wickham, everyone.

So, can you all hear me okay? Today I'm going to talk about tidy data, and not just tidy data, but kind of like tidier data. I'm going to talk a little bit about some recent work I've been doing with tidyr, and then I'm going to show you a bunch of tidy datasets that will likely make you feel uncomfortable in various ways. So, use that to kind of inspire thoughts about maybe what are some things that we need more than just—

But before we get into that, I have a challenge for you all, and that is: What is tidy data? There are three important principles behind tidy data. I want you to try and brainstorm them with your neighbor. You have one minute, starting now.

Okay, hands up. Who wants to suggest one of the three principles of tidy data?

One observation per row.

Right, you have one observation per row. What goes in the columns?

Variables.

So, hopefully each variable is a column, each column is a variable. And the last principle is that every cell contains a single value. So, give yourself a round of applause if you got those correct.

Today I want to talk about kind of two new tools. Like, this is tidy data, right? But basically you will never ever get a dataset in this form, or you will very occasionally, but it's cause for celebration. So, I'm going to talk about two new tools for helping get untidy datasets into this tidy form, and then I'm going to show you these datasets that are technically tidy but will likely make you feel uncomfortable in various ways.

Today I want to kind of focus on these two first principles of tidy data because they tend to kind of go along together. Like, if you fix one, if you make sure every variable is in a column, typically you'll kind of get the second one for free, or you generally kind of need to do the same thing.

The last one, where each cell is one value, this I think comes up most commonly when you are dealing with sort of weirder data like JSON and XML, where you end up with these tremendously nested lists and lists and lists and lists, and you need tools to kind of unpack those or rectangle those in various ways. Those are really important tools too, but not what I'm going to talk about.

So, there are these two main tools. I'm going to show you a couple of animations. I'm not very good at making animations, but hopefully they will kind of give you a sense of what the kind of key operations are.

There's two main operations, and the first one, you have a dataset that is kind of short and wide and you want to make it longer and skinnier. So, you do that kind of by dividing the data up into groups and then kind of duplicating the column names everywhere, then you sort of rotate them around and join everything back together. In this scenario we've gone from a dataset that's wide and short to one that is longer and skinnier.

And then of course we can go in the opposite direction. We can take something that is narrow and long and we can make it wider by basically doing the opposite approach, by kind of rotating in the opposite direction. Now, the thing that happens in this case, we're going to create some new variables, and you'll notice that not all of the original datasets have all of the new variables.

I think this is one of the things that's really fascinating to me about different forms, different representations of the same data, is what happens with missing values. Like, when we go back to this form, the fact that we don't have any information about the number of eggs that Harry has, that is implicitly missing in this form. That is simply a record or a row that is absent, not present. There's not an explicit missing value there.

But when we change forms, now we need to introduce some explicit missing value because of this structure. And I think sometimes you get datasets which have missing values that aren't really missing; they're imposed by the kind of the way that the data is structured. Sometimes you have datasets that have data that is really important that is simply like not present, and it's really useful to make those explicit and missing, to get back again to a rectangular dataset.

And these various transformations have many different names. So, if you have used a spreadsheet before, you've probably used pivot tables. Spreadsheets don't kind of talk about the opposite so much; they call this fold and unfold. In the reshape package they call them melt and cast, in the reshape2 package they call them melt and dcast, and in the tidyr package they call them gather and spread.

And unfortunately people had a lot of problems remembering the gather and spread. So, here's this first tweet from 2015, and I've got another one for 2016, and another one from 2016, another one in 2017, and another one in 2018, and another one in 2018, and still more to this.

So, spread and gather are kind of strange to me because at the time I wrote them they made perfect sense to me. And it was very obvious like which direction was gathering and which direction was spreading. And I remember having a conversation with Hadley about who the asshole was for them, and I don't even remember what the conversation was, all I remember was it involved like a tube of toothpaste, and I basically broke the connection I had so I could never remember which direction was which.

So, I think it's a really bad sign when even the author of the functions can't remember which one to use. And so what I want to talk about today is `pivot_longer()` and `pivot_wider()`, which hopefully it's obvious that `pivot_longer()` makes your dataset longer and `pivot_wider()` makes your dataset wider. Sometimes it amazes me like how long it takes me to come up with like obvious variable names, but there we are.

And the kind of neat thing about these variable names is that they're slightly data-driven. So, I did a little survey on Twitter. I can give you examples of my failures, so no great claims that this is a wonderful survey, but I showed people two different forms of the data and asked them, I said like, “How would you describe table A compared to table B?” And you'll see most people, the vast majority, selected wider and longer for these two forms.

So, it's kind of interesting just to verify that that was my sense, that longer and wider—a few people on my team had suggested maybe taller as a better name than longer, but pretty clear signal here from this data that longer and wider seem to be names that are pretty good for most people.

So, you can, if you want to, take a look at this analysis. The data is all up in GitHub and you can see my R code. I just want to show you this because I think, if I remember correctly, I also included some of the write-in answers. Some of them are pretty reasonable and some of them are pretty ridiculous.

So, I think people—I don't know, people suggest you should never have write-in questions on surveys for good reasons. So, a lot of very creative suggestions that did not make the cut. But I can hold them in reserve if I need to.

But to be clear, `spread()` and `gather()` are not going away. They will just kind of live on as is forever, and the next version of tidyr, the development version of tidyr, has these new `pivot_longer()` and `pivot_wider()` functions, and there's some evidence to suggest that people can remember these new forms through tweets. And my colleague Mine messaged me this on Slack, that she'd forgotten exactly how it works but could look it up much faster than any interaction in the past.

So, what I want to do next is kind of talk a little bit more about this pivoting. I'm going to show you some code and just talk through how these two new functions work.

Okay, so I'm going to start with this pretty simple dataset, and let me just move things around a little bit. Can everyone read this code okay in the back? Okay, awesome.

So, this is a dataset, it's a survey that surveyed people, asked them a bunch of questions, but this table summarizes their religion and their income, and the cells in the table are the number of people with each category. I think this kind of perfectly illustrates the problem with untidy data. Here we've got three variables, religion, income, and count, and those variables are stored in three different ways. We've got one variable, the religion, which is in the columns, we've got one variable that's spread across the column names, and then we've got one variable that lives in the cell values.

And you can imagine this is the basic reason that working with untidy data is so painful: because depending on how the variable is stored, you're going to need to use a different tool to work with that variable. If you imagine filtering to pick a religion versus an income or to find all the cells that had more than 100 people, you're going to need to use very different techniques for each of those operations.

So, what we want to do is, this dataset is too wide; we want to make it longer. What are we going to transform? That's the first argument. We are going to transform every column except religion.

What should the names of the variables go to in the new dataset? They're going to become a new variable called income. What should the values in the cells go to? They're going to become a new column called count. And so if we run that, we now get this nice tidy dataset where we've got three variables, each variable is stored in a column.

Okay, slightly more complicated example. This is the Billboard Top 100 for the year 2000. Again, you can see this is pretty untidy. We've got artist, track, and date entered; those are all variables already, but the variables are in columns. We also have the rank for each week from week one all the way up to week 76.

So, again we want to tidy this, we want to make it longer. What variables are we going to select? We want to modify all of the variables that start with `wk`, short for week. What should the names of that variable go to? It's going to become a new column called week. What should the values in the cells become? It's going to become a new column called rank.

The other point of confusion with `gather()` and `spread()` was also like, when do you put the name of a variable in quotes and when do you leave it as is? It's much clearer in `pivot_longer()` and `pivot_wider()`. When the variable exists, you refer to it without quotes. When you are creating a new variable, you put the variable name in quotes. So, if we do that, again we get a nice tidy dataset.

This is another case, this is a case, however, where we have these kind of missing values. This is a song, but it was only in the chart for seven weeks. But because of the structure of the dataset, because we've got all those columns, it has to be filled out with missing values for all of those 76 weeks.

So, it's not in those 76 weeks that rank is unknown, it's that it fell out of the top 100 and really these values just shouldn't exist. So, what we can do here is we can say `values_drop_na = TRUE`, and then that will remove all of the `NA`s. So we're saying those values are structurally `NA`s, we don't care about them, we want to get rid of them.

There's a few other little helpful features that you can do now. You can say all the names start with a prefix, and that just allows you to kind of strip that `wk` prefix off to get a nice week variable that is now integer, which is going to make your life much easier.

Okay, makes sense so far? I'll take that as a wild assent. Okay, more challenging example.

So, this data is about world health, this is data collected by the World Health Organization about tuberculosis. So, we have the country recorded in three different ways. So, we've got it as a name, we've got it as the ISO two-letter abbreviation and the ISO three-letter abbreviation. We've got the year, and then we have a bunch of columns with some fairly rich structure.

Right, so all of these columns start with `new` because these are about new cases, but that's basically kind of redundant because every single column starts with this prefix. Then we have a two- or three-letter abbreviation. You'll notice here, of course, like, some of those variables don't start with `new_`, they just start with `new`. Right, this is when you just start believing that the person who created the data is just messing with you at this point.

But so we've got `new` and then we've got some two- or three-letter abbreviation that tells us how the case of tuberculosis was diagnosed. Then we have a one-letter code which is the gender, and then the age range. So, if we are going to make this into a tidy dataset, the names of the columns no longer are going to go into a single variable, we're going to put them into three variables: the diagnosis, the gender, and the age group.

And so now we have to say, well, how do we do that? How do we break up that one string into three pieces? Well, you can use this pattern. We're going to supply a regular expression saying that it starts with `new`, optionally followed by an underscore, then we want to take all of the letters up to an underscore. That's going to be the diagnosis because it's in these parentheses.

And then we're going to take a single letter, that's going to become the gender, and then we'll take all of the other letters at the end and that will become the age. So, when we run that, we now get a nice tidy dataset. We've taken those variable names and converted them into three variables: the diagnosis, the gender, and the age.

Okay, so we're like getting more and more complicated each time. And now we're going to take another example. This one is from data.table because this feature is inspired by one of the really cool features that data.table had for tidying data. So, this is a slightly different problem.

Now I think the easiest way to describe this problem is we have multiple observations in each row. We've got some data about families. We've got the date of birth of each child and the gender of each child.

And again you can see we've got these structural missings here because it's probably not that we don't know the date of birth of child two and we don't know the gender of child two, it's probably this family only had one child. So, again we've got this structural missing value here. It doesn't really represent an observation that was not performed, it represents something that just was not possible.

So, how do we fix this? Well, we're going to use the same basic idea. The columns now have to do two things again. The names of the columns are going to go into two variables, and one of those variables has this special name `.value`.

So, rather than describing what values are in the cell, we can't do that, right? Because we've got both date of birth in some cells and gender in some other cells, we're going to say figure out the gender based on a component of the column name. This time rather than supplying a pattern, I'm just using a separator. So, the thing that comes before the underscore is the value, the thing that comes after the underscore is the child; maybe calling it child ID would make that a little clearer.

And again we've got structural missing values, so we're going to drop them. And again this gives us a nice tidy dataset in one step. Doing this with `spread()` and `gather()` required like three steps. I think gathering is just like you take stuff, you spread it back out again, which was annoying, and I think caused problems with losing the various types of variables because you had to cram them all together in one column.

So, I focused here mostly on `pivot_longer()` because the datasets you find in the wild tend to be too wide rather than too long. And that is generally not because people hate data scientists, it's because generally when people are writing data out they're not thinking about how to make it easier for other people to read in, they're thinking about how can I look at this and make the comparisons that I most care about most easily.

But I did manage to find, of course, in the wild—I should mention none of these datasets are like made up. Well, I guess this one's made up, but none of the other datasets are made up. Like I simply do not have the creativity to come up with the types of datasets that you actually find in the wild.

But now I want to show you one other dataset which does require a couple of steps. Oops, and I just pressed the wrong keyboard shortcut. This is some world data from the World Bank. We've got country, that's easy, we've got indicator, that's a little harder to know what that is, and then we have a bunch of columns which you can probably guess are actually years.

So, I'm going to start by like making it longer. I'm going to pick all of the columns from 2000 to 2017. The names of those columns are going to become a new year variable. I don't know what the values should be yet, so I'm just going to call it value.

And now I get a tidier dataset, but we also have this indicator. I can now count it just to see what's going on there. We've got four values there. Any guesses as to what those cryptic abbreviations might mean? Any World Bank data experts here?

Pop, probably a good guess, population, grow, maybe growth, GTL total, and then I think the only thing you can really like guess is urban, which is shorthand for urban population. So, we've actually got four variables here, right?

The total population, the total population growth, the urban population, and the urban population growth. So, this is a case where we have a dataset that is too long and we need to make it wider. So, now we're going to use `pivot_wider()`.

`pivot_wider()` is the opposite of `pivot_longer()`, so instead of `names_to`, you have `names_from`: what existing column should the names of the variables come from, and then what column should the values in the cells come from? And so when we do that, we now get a nice tidy dataset. The variable names aren't the best still; you could fix that up later, but we basically have a nice tidy dataset where each column is a variable, each variable is a column.

And I should mention that if you want to see any of those examples or many, many more, they are available in the pivot vignette in tidyr, which goes through all of those examples and many, many, many more. One of the things that kind of struck me as I was working on these functions and thinking about how to document them, it made me reread the documentation for `gather()` and `spread()`, and I just wonder, how did anyone figure out how to use `gather()` and `spread()`? The documentation, I mean, it's okay, but there's just nowhere near enough of it and nowhere near enough examples.

So, now there's this vignette which hopefully covers a very wide range of situations which you can use to model your data tidying. So, those are the new `pivot_longer()` and `pivot_wider()` functions that, in the development version of tidyr, you can install from GitHub and you can try out now.

What I wanted to finish up with is an attempt to make you uncomfortable by showing you some tidy datasets that at least make me feel uncomfortable, but leave me with some kind of questions about whether this is the right way to store these datasets. I'm going to show you three datasets. They're all tidy because they all have variables in the columns, each row is an observation, each cell has a single value, but I think there's something a little wrong with each of them.

And this work is very much inspired by Codd's third normal form. How many of you have heard of Codd's third normal form? Okay, how many of you think you understand?

So, this is the definition of Codd's third normal form from Wikipedia. It's actually really annoying on Wikipedia because Codd's third normal form is Codd's second normal form plus one thing, second normal form is first normal form plus one thing, so I can just stitch them together across multiple pages. But just take a read of these.

I think these kind of illustrate the worst possible type of jargon, which is jargon which takes ordinary words and uses them with special meaning. Because I think if you read these, you understand each word individually, but when you combine them, they basically mean nothing. Right, you know what's known, and you may not know what non—you know what prime, like prime numbers, like non-prime, so maybe composite numbers. You know what attributes are. Transitive dependent, that's a little bit more technical, but you can guess.

And so what I'm going to attempt to do is kind of explain to you Codd's third normal form in a way that at least I can understand and hopefully you can understand as well. So, I'm going to show you three examples, three datasets. These are tidy; they each violate Codd's third normal form in one way, and hopefully when you look at them and think about them, you will feel mildly uncomfortable.

So, the first dataset is a dataset that is built into R. It is called the `DNase` dataset, and it is basically a dataset to do with calibrating a laboratory test where we've fixed concentrations and we've measured the optical density, and we've repeated that multiple times so we can build up this kind of curve so in the future we can measure the optical density and go back and guess at what the concentrations are.

So, I want you to take a look at this dataset, discuss it with your neighbor: what makes you feel uncomfortable about this dataset? You've got one minute, starting now.

Okay, hands up. So, let's do a quick show of hands: who felt some degree of unease with this dataset? Okay. Does anyone want to say what makes them feel uneasy about this dataset?

There's no combination of variables that uniquely identifies each observation. You can see there's some replicates here, right? We've repeated each measurement twice, but you've got no way to kind of refer to one of those except by using the position, which is not great. So, we can fix that by adding another column which just records whether it's the first replicate or the second replicate.

Now, you may kind of wonder whether that's, I don't know, just like, what's the point of that? I think one of the things that I think is reasonable evidence for is whenever you're doing a lab experiment, recording the information like this is really, really important. And if you're doing an experiment with multiple people, recording the person who did each experiment and then looking at that in your analysis will often turn out to be the biggest explanatory factor. So, I think it's really good to make sure you're thinking about that and recording it.

I've also drawn a line here to kind of separate these variables into three groups. We've got variables whose main purpose is to identify the observation, and then we have variables that we've actually measured. Right, so in this case if you listen to my explanation, you'll know that concentration is fixed by design, and if you didn't pay attention, you'll at least be pretty suspicious that you've got two pairs of identical values every time.

So, these are things that you could basically write down. These are your experimental design. You can write this down in advance of doing the experiment, whereas this column, the density, that is what you're actually measuring in this case.

Okay, another dataset. This is the Billboard Top 100. I want you to look at this and think about what makes you feel uncomfortable, apart from “Baby Don't Cry” being in the top 100, or “The Hardest Part of Breaking Up,” I think.

I want you to look at this dataset, again talk it over with your neighbor: what makes you feel uncomfortable about this dataset? You have one minute, starting now.

Okay, hands up. Let's do another quick show of hands: who felt some unease with this dataset? Okay, I'm going to make one change to the dataset. I'll go back and forth. Okay, see what the difference is.

Does this dataset make you feel more uncomfortable? So, what's concerning about this dataset is that we have facts, the same fact recorded multiple times, right? The fact: who was the artist of “Baby Don't Cry”? Is it 2Pac or is it 3Pac? Obviously we can use our knowledge to guess, but whenever you have a fact repeated multiple times in your dataset, that gives it the opportunities for inconsistencies to arise, and I think you really want to resolve those before you do any other analysis.

I think there's also kind of a statistical question here: how many pieces of information do we actually have about the artist? We've repeated it in every column multiple times, but these aren't unique observations; it's the same piece of data repeated again and again and again.

So, how do we fix that? Well, I think it turns out we don't actually have one data frame here; we actually have two data frames. We have one data frame that records facts about a song, like who the artist was, when it entered the top 100, and then we have another dataset: for each song, for each week, what was its rank?

Now, I'm not sure whether this form is actually easy for analysis or not, but I think this is a form that's really important to go through so you can make sure that you do not have inconsistencies in the data. Oh yes, so there's also a problem here. I have used the song name as the identifier for the song, which works fine for a single year of data because generally one band will not copy the song name from another band in that year. That would not work over a longer period of time, and you'd have to identify it maybe by both the artist and the track name or come up with some kind of made-up unique identifier.

We've got one last example which comes from an Excel spreadsheet produced by the Census Bureau in the US, and my experience is that Excel spreadsheets produced by government agencies invariably skew towards maximally untidy. So, this spreadsheet basically records for each year, for each month, how many construction permits were required for. And if you kind of look at this spreadsheet, it's quite amazing the different ways that variables are recorded.

Each sheet has the seasonally adjusted rate in one table and not seasonally adjusted in another, and then each sheet in the spreadsheet is a different variable, basically stepping along from permitting to authorized to started to under construction. But I'm not going to show you the full glory of that dataset. I'm just going to extract a little bit. I'm going to do a little bit of tidying up so we have a tidy dataset now where each column is a variable, each variable is a column.

Again, take a minute, look at this dataset. What makes you feel uncomfortable? Okay, hands up. So, who feels uncomfortable with this dataset? Yes, they are the most uncomfortable. And why do you feel uncomfortable?

Yeah, so either the region is missing or the units are missing. We don't actually have any information about the combination of units, number of units, and region. We don't really have one table here; we have two separate tables, one which gives us information about the number of units in each region, the number of units made in each region, and another table which tells us about the size of those units, whether it's a single-family dwelling, a 2- to 4-family dwelling, or an apartment building.

So, I've shown you three datasets that hopefully made you slightly uncomfortable, or just my presentation style made you uncomfortable, but I think it's important to think like these are all tidy datasets, but they're not like perfect. They had some problems with them that are kind of revealed by Codd's third normal form. And so what I'm trying to do is take those ideas of Codd's third normal form and explain them in a way that most people can just kind of get without too much of this specific database jargon about keys.

And so I think it's really useful to think about variables falling into two classes. A variable is either a key, it serves to identify an observation, or it is a measurement, i.e., something that you actually record on the observational unit. And so if you do that, we can start to kind of attempt to refactor Codd's third normal form.

Unfortunately, unappealingly, my attempts at third normal form have only ended up with two principles, which makes me concerned I've missed something, but basically you want to ensure that every observation is uniquely identified by a set of keys. That is what defines the key variables, is what defines your observational unit. And then everything you measure should be a property of the observational unit defined by all of the keys, not by some of them.

So, if we kind of go back to our various examples, let's click all the way back. So, DNase, we didn't have any combination of variables that uniquely identified our observation. And that makes defining what an observational unit is here, and I think it makes it hard to be precise if we start to model this using some kind of hierarchical model, it makes it more challenging to be precise about exactly what our model is.

In this case, what are our keys here? Our keys: year, track, and week. And if they are, then artist doesn't really belong to those combinations of keys. And again in this case we have a slightly different problem. We have four keys, but none of our measurements use all four of those keys, which are basically the three properties of Codd's third normal form.

So, this is still a work in progress. This is challenging, of course, because this definition works because I have just introduced some new jargon, hopefully jargon that is a little bit more intuitive, I think, to statisticians and data scientists.

I think one of the things that I have found appealing is this thing of being precise about what an observational unit is. That is something that really kind of puzzled me in the original tidy data paper, something that was very difficult to define, but now we can say an observational unit is the unit defined by the keys. It's a little bit circular because one of the keys I want to decompose, but, you know, I think there's something interesting here.

So, as I'm going to continue to refine those definitions, there's a few other things I've been working on in tidyr as well, and I mentioned earlier that we also have this problem of what happens when you have multiple values in a single cell, and there's a few ways that that can happen. One way that it can happen is instead of having a single number in a cell, you can actually have a data frame in the cell. And so we have `nest` and `unnest`, which I've been tidying up for a while, which make it easier to go between these two forms.

This form I think actually turns out to be really useful when you're doing various types of modeling because now you can have a data frame with one column, for example, that has all the training datasets, you have one column that has all the models corresponding to those training datasets, you have another column, your test datasets, you have another column for your predictions, and you keep all of those things together in a data frame so that you always operate on them in parallel.

There are now two new pieces to this, so `unnest` can be kind of broken down into chopping and packing. So, if you unchop this, you get what I call a packed data frame. A packed data frame is a data frame where one of the columns is a data frame.

And this is something that you've been able to do in R for a very long time. No one has done it, and when I kind of discovered you could do this, I scratched my head for a while. Like, this seems cool to me, but lots of things seem cool to me but have limited practical application.

And the thing that really sold me on this is it's a useful intermediate form. It's like when you draw it out, it just looks like a table where you've got a cell in the column here. And judging by random Excel spreadsheets you see on the internet, people love this way of structuring data. So even if this kind of exists just as a way of modelling data in the wild and you might actually use it for analysis, I think it's important to think about this, and then we can decompose nesting into these two simple operations of chopping and unchopping.

The other way that you can have complex data and multiple values in a single cell in R is you could just have a vector. And the problem with a vector is you don't know whether the vector should go this way or does it go this way. A vector doesn't have a—it's not obviously a row or a column vector in R. And that implies that you really need not just `unnest`, but you need to unnest directionally, either making a wider data frame or making a longer data frame.

So my intuition is if you work with JSON a bunch and you struggle to take these very deeply nested trees and turn them into nice rectangles that you can work with, my intuition is that `unnest_wider` and `unnest_longer` should make that much, much easier. There's also another new verb that I've been working on very recently called `hoist`, which allows you to kind of reach in at any length inside a deeply nested list and pull it out to be a top-level variable.

And those functions are available in the development version. Their documentation is so-so, and I am working on a vignette at the moment. So if you have crazy JSON examples that seem really difficult to work with, in the very near future I will be soliciting those on Twitter.

So just to finish up, if you do want to learn more about these new pivoting functions, you can read the vignette that's included in the development version of tidyr. The code is surprisingly well tested. It's pretty well documented, I think.

If you are brave enough to install from GitHub, there shouldn't be any crazy breaking changes in there, and there certainly won't be for release. If you just want to try it out, `spread` and `gather` remain the same, so you can go ahead without worrying about breaking your own code. But `pivot_longer` and `pivot_wider` I think should be much, much easier to use, and hopefully the payoff of switching to them for new code should be quite high. Thank you.

Thank you, Hadley. Does anyone have any questions? Boris is going to walk around and get the microphone.

In principle, yes. In practice, that depends on being able to actually generate the SQL to do that. There's an issue. It's already an issue on this for dbplyr. It's just a matter of figuring out—so SQL Server has a pivot function, but no other database does. So it's a matter of figuring out how to generate all the SQL that actually makes this work, which is totally possible, and I probably will do it one day. But I'm kind of hoping—where is this? Here we go. Yeah, let me just make this clear.

Yes, in fact that is there in the current version, the version that just got released a couple of days ago. It's a little hacky, but it allows you to kind of, in here somewhere, yeah. There we go. All join functions gain a `sql_on` argument that allows the specification of arbitrary join predicates, which is basically what you're asking.

Another question? We can just like play pass the parcel, and whoever the music stops, you have to ask a question. Come on, we really are playing.

Sorry about the—oh, currently `pivot_longer` and `pivot_wider` are really slow. That will hopefully be resolved. That will either be resolved before release or shortly after release.

One of the reasons that they're slow is because they're designed to be very general, because they're built on top of this vctrs package. So one of the other kind of problems in `spread` and `gather` that could occur is if you're working with variable types like dates and factors and things, if you spread and gather then you can end up kind of messing up the variables in various ways.

And the idea of vctrs is to try and solve that problem systematically in a way that we can use throughout the tidyverse. And tidyr has been kind of the first test bed. And so me and Alan on my team have been working on rewriting a bunch of vctrs in C. It's much faster, so it provides a performant as well as correct underlying layer for packages like tidyr.

We got a question, if you want to pass. Thank you.

Just looking at the wrestling with the nested data structures, there's quite a synergy between the nested data structures and the stuff going on in the group by. And even in the group by world, I believe we have nested levels. What do you see? Do you see a synergy of those two worlds coming together, or a synergy just perhaps in software with different now?

Yeah, I have a picture somewhere. What did I call this? Yeah, so I've been thinking about this quite a lot. And for me, thinking about this involves drawing a lot of pictures.

And so I think in some ways, understanding the pivoting transformation is actually kind of easier when you think about the data being nested, because you can see you're just rotating this. And this is why it's called pivot, because when you get to this point it's very much just like rotating things by 90 degrees.

So an earlier version of this diagram had slightly more arrows, and I was thinking of it as the grand unified theory of tidy data. Unfortunately that kind of fell apart. But you can see this is kind of like my design process: a lot of sketching out how things should work.

Another really interesting connection is to joins, because you can also kind of think of a join in many ways as going through kind of a grouped form, and there's connections to Cartesian products and stuff. So, I mean, basically there's a bunch of really interesting connections there, I think, and it'll get sort of winnowed down when I start writing this up.

Yeah, thank you. CUDA, this thing, right? The type of problem we are solving in vctrs, I did not think that would be helpful, basically.

Maybe. It shouldn't be like the stuff we're doing in vctrs is more, I don't know. I don't think it needs anything quite as extreme as CUDA. It's just like standard C programming.

Yeah, but then you have to worry about—there's some, I feel like CUDA across multiple platforms starts to get challenging, and then getting it working on CRAN to go on Windows is challenging, if I remember correctly.

Thank you very much for your talk. That is where you can have two data frames and use the key variable in them. My question, well, not a question, it's a comment. Would you like to put a data frame in if you trade workflow because I found purposes and so much? Do you have any future plans for that?

Yeah, I don't think we have any future plans to create Bioconductor packages, but we hope that Bioconductor packages copy us, I guess, basically. Yeah, I think a lot of these ideas Bioconductor explored using S4, which I have complicated feelings about. But it's sort of also unfortunate that these are fundamental ideas that are not really related to biological data in any way. They really need to be in CRAN packages so you can use them on whatever your domain is.

Another—could you tell us a bit about your collaboration with—

Yeah, so very recently, or I guess it's not that recently now, Wes McKinney founded Ursa Labs, which is kind of, I'm not quite sure what the word is, it's sort of hosted at RStudio. So we kind of provide sort of administrative infrastructure. The idea of Ursa Labs, part of it is this idea, this Arrow project, which is an efficient way of storing columnar data in memory.

But the kind of idea is, let's figure out the best or a good way of storing data and let's agree on that across programming languages, so that you can use the same data living in the same place in memory regardless of what programming language you use. And so the hope through the Arrow project and other things that he's working on is that the actual programming language you're using kind of becomes less important, and it becomes easier and easier to collaborate, to do data science projects across multiple language boundaries.

Because I think it's very clear, when I talk to data science teams in industry, the vast majority of data science teams use both R and Python. It is pretty unusual to find teams that are exclusively R or exclusively Python. And so it's really important to kind of answer that at RStudio, to facilitate that, to make sure that R users can seamlessly interact with Python users. And I think this is just really important.

The other kind of, I think, trend is that generally fast Python code is fast for the same reason that fast R code is fast, namely it's been written in C somewhere. And so if you're going to do that, we don't really need to have a Python C implementation and an R C implementation. Let's have one C implementation and then build on top of that.

That's kind of the idea that underlies Arrow, that underlies Stan, a Bayesian computation framework. That basic idea underlies TensorFlow: separate out the specification of the task from the actual implementation so that you can use whatever high-level language optimized for humans you want, and then behind the scenes the code is translated into something that's really optimized for computational performance.

Where is the microphone? Okay, cool. Yeah, so I think what you're asking about is this gt package by Rich Iannone. So gt is short for grammar of tables, basically.

So the idea of this package is you have your data in tidy form and then you have some easy way of turning that into a table that's designed specifically for comparison and communication. It's a really nice, it's a really slick package, and Rich makes really awesome interfaces.

I guess this is a slightly different—that is a really interesting question. And it's sort of easier for me to tell you the sticking points that we've already identified and fixed. One of those was, one of the sticking points we identified was it was really painful to get data out of Excel and into R. And obviously Excel, for better or for worse, is where the majority of data lives in this world.

So we've invested in that. So I think a lot of the things I think about is that very initial sticking point: I have some data in a program that I'm already happy with, and if I can't get that into R, what's the point?

I think the other thing I kind of think about, and that we've been spending some time on lately, is not necessarily the big things but just lots of little small frictions. And I think that's particularly inconsistencies between different functions. And so one of the things we've been thinking a lot about is how can we be more consistent, which is getting kind of harder and harder.

Now it's hard enough to be consistent within a package, but now we have multiple packages in the tidyverse and we want them to work together as seamlessly as possible, with the idea that if you've learned one function in one package, that makes learning another function in another package a little bit easier.

And I think what we've been doing there, what I've been doing—this is basically the next book that I am working on—is to try and kind of elucidate the principles by which we design functions, which is kind of sort of morally challenging because there's a lot of things that I can just point at and say, like, that's wrong and you should do it this way, but I can't explain exactly why.

And so the goal of this book is to force me to do that, to explain, this is an anti-pattern, this is something you shouldn't do, and instead you should do this, with the hope that a data scientist isn't going to read this book. But the idea is that by making this explicit, we can be more consistent within the tidyverse, and then eventually other people can read this and they can make their packages consistent with the tidyverse too.

And the thing I've contemplated is maybe eventually we could have some kind of tidyverse-like stamp of approval where we'll badge your package as being tidyverse compatible, and then that means if someone's familiar with the tidyverse, they can just pick up your package and use it, and the idioms are familiar. But we can't do that until I can actually say, what does that mean? What is a tidy API?

I've already written, I don't know, I guess I've already written like 25 chapters. These are not like chapters in *Advanced R*; these are all going to be like two or three pages. But there's clearly a lot of things that are in my head that I've never really gotten out onto the page before, but things that we spend a lot of time talking about within my team at RStudio, and hopefully we can make this available to everyone.

I mean, my sense now is already statistics is kind of a minor user of R, that it's just exploded in so many other fields. I think 10 or 20 years ago, when you looked at the typical R user, they were someone who had or was getting a PhD in statistics. That is, I think, definitely no longer the case. It's been used very, very widely.

And I think part of that is sort of related to the distinction between statistics and data science. And that, in some sense, in my opinion, the fact that data science exists is a failure of statistics. Or certainly my vision of statistics has always encompassed what we would now call data science. It's just sort of a shame that academic statistics departments by and large did not understand many of the problems that actually make data analysis hard in practice.

So I don't know, I think that's kind of already happening. Statistics is not dead. It's really important, but it's just one small part. And to come back to Jenny's point, you can't do statistics until you've got the data into R, tidied it correctly, you've done some visualization to understand what model you need. It's very much at the end of the pipeline.

Oh yeah, that's sort of beyond my scope. I know Kara and Karl Broman wrote a nice article. I think the other thing that's really about thinking about how to reach out to people where they are today: they wrote this nice article, “Data Organization in Spreadsheets,” which is kind of, how do you teach these ideas to people using spreadsheets? I think that sort of activity is not something that is rewarded traditionally in statistics, but this is so freaking important.

That's an interesting question because I think the answer is kind of yes and no. I think Tableau's strength is that it's designed to be used by MBAs. Are there any MBAs in the room? Maybe not too many. It's designed to help people who are not deep technical experts in the data to try and do some basic visualizations and analysis.

Whereas Shiny, we tend to see it used more by specialist data science teams to create dashboards and tools that integrate complex modeling. They're bringing in data from multiple databases and integrating it and doing complicated stuff to it to create something that is then pretty simple and can be shared with an MBA.

So yes and no, I think they're by and large complementary because they're different. Tableau is primarily self-service, whereas Shiny is more about helping your data science team be as effective as possible so they're not continually making a new report every time someone asks. They can develop self-service apps, but it's a little bit more constrained. But that also means they can bring all of their data science skills to the table in a way that's harder to do in Tableau.

Thank you very much for everyone coming out tonight. I'd like to thank Dr. Mine Doğucu for organizing this event. She's very, very crucial in making this happen. And of course, join me in thanking Hadley for his brilliant feedback.
