# What Makes a Good Function

Good morning. So today I wanted to talk about the design of everyday functions, which is a bit of a weird title but is inspired by this really nice book by Don Norman. How many of you have heard of this book or read this book? Okay, if you've never read this book, I highly, highly recommend it. And we'll kind of see a little bit why this weird-looking teapot has to do with data science and R.

In coming up with this talk, lately I've been thinking a little bit about some of the differences within the data science field. Data science is a pretty broad field, and there's a lot of different people doing slightly different things. And one continuum I want to talk about today is this kind of continuum between the practitioner versus the programmer.

So I think the difference here is like if you're a practitioner, you're doing data science directly, right? The data is right there in front of you and you are interacting with it. You're exploring it. And if anything goes wrong, you can easily spot the problem and then fix it quickly because the data is right there in front of you.

At the other end of the spectrum, I think there's more of a programmer mindset where you're no longer directly interacting with the data, but you're interacting with it via some kind of intermediary. So you might be someone like me who writes packages. I don't really do much data science anymore. I just make tools that other people use to do data science.

Or you might be putting your data analysis code, data science code into production, where no longer is the code running right there in front of you on your computer. It's running in some other computer that's a little bit harder to access. And I think this kind of makes quite a big difference to the way that you write code because this is all about what happens when something goes wrong.

So when you are interacting with code that's right there in front of you, you can hear when your code screams. But when you're either writing an R package or you're putting your R code in production, no longer is the code screaming directly to you. It's going to break and somebody else is going to scream at you.

And so this is what happens when I make a mistake in a package, right? Nothing happens to me. I don't have any problems, but other people have problems and then they complain to me. We'll see a few of those shortly.

And so recently, Yihui Xie, the author of knitr, wrote this really nice blog post kind of contrasting another aspect of this tension between the practitioner and the programmer when it comes to how do you interact with your data science code. So he's written this really nice—it's pretty long, but I highly recommend it—blog post called “The First Notebook War,” which kind of discusses some of the tensions between a notebook interface, which normally is the primary interface in the Python community with Jupyter notebooks, and the sort of more IDE interface that you might find more in the R community. So really, really great.

And I think it's important as the field of data science gets bigger to recognize that no matter where you are on this spectrum, you can still be a data scientist. I sit in probably quite a different place to you in this spectrum, but this doesn't make me better than you. It just makes me different.

And I think throughout your career—so I kind of put myself way over here, right? I don't really do any data science. I just make tools for other people. And I suspect most of you are more on this spectrum. You're doing lots of data science yourself.

Maybe over time you're building more tools for other people in your team to use or you're putting more code into production where you're not interacting quite so directly with this data anymore. And so I don't think this is an inevitable transition throughout your career. You'll kind of move back and forth. But I think it's really useful, and what I want to focus on today is moving a little bit more in this direction.

In particular, I want to talk a little bit about some of the differences in coding style between being a practitioner and being a programmer. Because when you're a practitioner, I think you're really having a conversation with your code and your data, and you can tolerate a lot of ambiguity. If something goes wrong, it's okay. It's okay for functions to try and guess what you want because if they guess wrong, you're right there to have that conversation and resolve any problems.

But when you're a programmer, you really want your code to complain early and often. So what I want to talk about today is how do you pick functions that do that, why should you do that, and how do you kind of write your own functions that work in that way. And I'm going to start off with a slightly weird question, and that is: what makes a good door?

There's this door on the 10th floor of the Vox Media office that I hate so much. God damn it.

You ever get this door wrong?

Pretty regularly.

Have you seen people misuse it?

All the time, every day, constantly.

Me too, Kelsey. But here's the thing. As soon as you start looking for confusing doors, they are everywhere.

It's push.

Why?

And I really appreciate that this hotel also has these doors which have pull handles on them and a sign that says push. And so I really like this quote from Don Norman, which is like when you use a door incorrectly, it's very easy to think, oh, I'm so stupid, how could I do that wrong? But when you see many people again and again and again using the door in the wrong way, it implies it's not a problem with the people, it's a problem with the door.

And I think this applies equally to R functions. So when you see R functions that people just cannot use, like they cannot remember the difference between `spread` and `gather` and they have to Google it every single time or have to look up the documentation again and again and again, you shouldn't blame yourself when you're using those functions. You should blame the author of those functions.

And so similarly, people have been asking this since 2015. So when I look at this, I think, well, maybe there's something not quite right with the design of the `spread` and `gather` functions. Another frequent source of complaint is how do you get rid of a legend in ggplot2. So again, I've just given you a small selection of the many, many, many tweets.

And so what I want you to think about is when you find a function hard to use, you shouldn't necessarily blame yourself. Like don't think, oh, I'm stupid. Think, oh, Hadley's stupid because he designed this function wrong.

And I've kind of included this quote here. This is really aimed at me, not at you: “Whenever you think that something is clever and sophisticated, it's very often self-indulgent.” So I think it's really important to think about the design of functions.

What makes things in the world easy to use? One thing that makes things easy to use is these affordances. When you look at a door, can you tell whether to push it or pull it? And so I wanted to talk first with functions about some clear examples of what makes a bad function.

How many of you are familiar with the word? Okay, this is not a common English word. This is a specific programming word. And if you've never heard of it before and you want to hear a funny programming talk, I highly recommend listening to this talk. And I will not explain what is, but I'm going to show it to you so that you will understand.

So I'm going to show you a little snippet of R code. This is a really simple snippet, right? Hopefully you've probably all used each of these functions individually. You might have created factors before and you might have tried to combine them together.

So what is going to happen when I run this line of code? What am I going to get? So try running this line of code in your head. And if you do so, you'll get `1 1`.

This is pretty surprising, right? If you concatenate a factor A and a factor B together, you're going to get two 1s. Or say I have a date, today's date, and I have the time, lunchtime, and I combine those together in a vector. What am I going to get?

So I get today and then I get this date that's even hard to parse as a date. This is the date in the year 4,210,927 on January 24th. It's pretty surprising, right? This is a moment.

And what happens if you do them in the opposite order? If you put the lunch and then today? Well, you get today's date at lunchtime and you get a date in 1969.

What happens even if you look at a date-time the wrong way? So here I've carefully created lunchtime. I realize probably 12:00 is not lunchtime. It might be 1:00 p.m. here. But I've carefully created it in the Belgrade time zone.

What happens if I just concatenate that vector with nothing? Well, I lose the time zone. And what happens if I concatenate it with nothing?

Well, I lose everything and I just get this number. So these functions are surprising, right? These are moments. Like, it’s more surprising than, like, what?

And so I wanted to use this to kind of illustrate one aspect, I think, of what makes a good function. And that is, without knowing the full context of the function, can you, just by reading the source code, reading the code of that function, guess what type of thing it’s going to return?

So I’m going to use type here in the ordinary language meaning, like the ordinary human language meaning, like what’s the type of this thing? Not in any kind of specific meaning, but like, is it an integer or is it a factor or is it a data frame? Like, what type of thing do I get when I call this function?

And to make it kind of clear that I’m writing this sort of pseudo R code, I’m going to put the types in these angle brackets. So I’m going to summarize those surprising results that we just saw by saying if you concatenate a factor with another factor, you’re going to get an integer, which is surprising. Or if you concatenate a date-time by itself, you lose the time zone of that date-time. Or if you combine a `NULL` and a date-time, you get a double.

Right? These are all things that are a little bit surprising. And I think by and large, it’s bad for a function to be surprising. You don’t want to be surprised when you are calling a function, particularly a function that is so kind of low-level as the `c()` or combine function.

And so to think about this a little bit more, we need a little bit more terminology. And so you may or may not know, but in R, there are four atomic vectors, so four types of atomic vectors. So these are called atomic vectors because these are kind of the atoms of R. Pretty much everything more complicated in R is built up, every more complicated data set particularly, is built up from these simple foundations.

So we’ve got logicals, that’s true, false, and missing. We’ve got integers and doubles, which are often collectively called numeric vectors because in R typically the difference between an integer and a double isn’t that important. And then we’ve got character vectors. These are the four types of atomic vector in R, the four building blocks that the vast majority of more complicated things are built up from.

And when you’re using `c()` with atomic vectors, the rules turn out to be quite simple. So if you combine a logical and a logical together, you get a logical. If you combine a logical and an integer together, you get an integer. And if you kind of carefully read this through and you kind of think about this a little bit, you might realize it’s easy to represent this in a table.

So on the left-hand side, basically if you combine a logical and a logical, you get a logical. If you combine a double and a character, say, you get a character. Right? So this is just summarizing those results.

And if you stare at this table for a while, you’ll notice that it’s symmetrical. Hopefully it’s symmetrical. If it’s not symmetrical, it’s because I’ve drawn it incorrectly. But you should be able to see it’s symmetrical.

And if you study this a little bit longer, you might kind of notice that you see the same sort of pattern in each row, in each column. And that is, when you’re combining one of these four atomic types, the most complicated type kind of always wins, or the type that can represent the most number of values always wins. Right? There’s three possible logical vectors, true, false, and `NA`.

There’s like, well, I can’t remember exactly how many integers there are, but there’s definitely more doubles, more real values than integers. And then of course there’s even more character. A character vector can contain a string of any length, so that’s the most complicated.

So we can simplify this even further. So basically whenever you’re combining two atomic vectors, you just put them together on this diagram and you just follow the arrows until they meet up. Following the arrows is very easy here because it’s just one line.

And so I think even if you’ve never explicitly learned this before, just by using R, you kind of pick this up. So there’s this theory here. It’s a pretty simple theory, right? Because I can show it on this diagram with just three arrows.

So it’s a pretty simple theory. But you don’t have to learn it because it’s simple. Just by using R over time, you’re going to internalize these ideas.

And I think this is kind of, to me, one of the big benefits of theory. It’s not that when you’re starting out you should learn this theory, but because there is this underlying structure, as you learn R, you’ll kind of internalize some of that theory yourself and it’ll allow you to make accurate predictions about what a function is going to return.

And so this is kind of my hope in tools like ggplot2 and dplyr, that there is some rich and, in my opinion, beautiful theory underlying that, but you’re not forced to learn that theory right from the get-go. You can just experiment and because there is this theory, you’ll kind of learn it yourself, you’ll discover it yourself, and then later on if you want to go back, you can formally study it, and I think that’s often helpful, but you’re not forced to do that from day one.

Now, the place where `c()` starts to break down is when we start to move away from these atomic vectors. So the next level of complexity up are these S3 vectors. So these are called S3 because of complicated historical reasons. These are created using the third version of the object-oriented system from S, so S3.

And these are not atoms, these are things that are built up from these atoms. Because when you look at these atoms, you notice there’s lots of really important data types that you cannot use. So for example, three really important data types, which I’ve shown you a little bit already, are factors, `POSIXct`.

Again, `POSIXct` is just a really bad name for date-times. POSIX is this—I don’t even remember what POSIX stands for, but it’s some, like, standard. And then the C and T stand for calendar time. So whenever you see `POSIXct`, you just have to translate that in your head to a date-time.

This is something measured like this: a date is measured to the nearest day. A date-time is measured to the nearest second or fraction of a second. And it has this unfortunate `POSIXct` name.

So under the hood, if you peel back sort of R’s lies about a factor to you, you discover a factor was actually an integer. And if you peel back a date or a date-time, you find that under the hood it’s actually a double vector, a vector of real numbers. So on top of these atomic vectors, we can use R’s S3 class to build up these more complicated types of vector which allow us to represent other types of data that we need.

And so recently I’ve been spending a lot of time on this. There’s a new package called vctrs which I have, which has, I think, a pretty awesome logo. And the hope of the vctrs package, however, is that you will never have to know about it or learn about it, but it will provide this kind of theory that describes how these different types of vectors should work together.

And so that when new people like me are developing new packages, we can make sure that there’s this underlying theory that you can learn, that you don’t have to learn explicitly, that you just pick up over time. And so that when you’re running functions, when you’re using functions, your naive predictions based on what you have learned, what you have seen in R already, are more likely to be correct. You don’t have to learn some rich and complicated theory in order to make accurate predictions. Your experience alone should be enough.

And I think this idea of types is a fairly good lens to kind of look through, look at different packages in the tidyverse. So for example, the dplyr package, the key verbs in the dplyr package are all about data frames, right? `mutate()`, `filter()`, `select()`, `arrange()`, and `summarize()`, they all take a data frame as input. You know, you give them some additional arguments in order to tell what to do, but they all start with a data frame and they all return a data frame as well.

So one way that I sometimes see people using dplyr incorrectly is they try and use dplyr when they’ve got individual vectors or individual columns. That’s not what dplyr is about. dplyr is about, by and large, working with a whole data frame.

So I think thinking about these types, this kind of big picture, like what’s the type of this thing I’m working with, is a really useful high-level way of framing what does a function do. And then the last function down here, which is a little bit more complicated, is the `group_by()` function.

So the `group_by()` function in dplyr is a little bit weird because it doesn't really do anything, right? When you tell dplyr to group your data, that function doesn't really do anything. It changes how all of the other functions behave. So all that `group_by()` does really is it takes a data frame and it returns this grouped data frame which all of these other verbs know what to do with.

Now, there are a few exceptions to this rule in dplyr. So most of the dplyr functions have to do with data frames. But dplyr also provides some functions that help you work with individual vectors. So how many of you have heard of the `ifelse()` function before?

Okay, well, since you haven't, let's do a quick demo. So there's an `ifelse()` function in base R. Let's just create some random numbers. Here's 10 random numbers.

And what `ifelse()` allows you to do is say, like, if `x` is greater than—or let's say less than—0.5, I want it to say heads, and otherwise I want it to say tails. So `ifelse()` is like a vectorized if statement. So it's going to say for each of the elements in this vector, if it is true, say heads; if it is false, say tails. So if you've never heard of `ifelse()` before and that is all you remember from this talk, hopefully you've still got your money's worth.

So there's `ifelse()` in base R, and then dplyr also provides this `if_else()` function. And why does it do that? Well, if you look at the documentation for `ifelse()`, you can see, what does `ifelse()` return? And so `ifelse()` returns a vector the same length and attributes as this test vector.

So that's this thing, which is a logical vector. And then through magic that I don't want to explain, sort of the C magic, because you've got a logical vector and you combine it with a character vector, you get a character vector. So that's what the result of this `ifelse()` function is.

So if we kind of write it like types, how do we describe what, if you have a logical vector here and a character vector here? If you read the documentation carefully, it feels like this should return a logical vector. So basically `ifelse()` in base R has these weird semantics around type that are very confusing to me.

And so instead I created this `if_else()` function in dplyr with the idea that it would be easier to understand. I don't know if I've succeeded in that, for reasons I'll show you shortly. But the idea should be fairly straightforward, right? The first thing you give `if_else()` is always a logical vector, then you give it what it should return if that logical is true, and then you should give it what it should return if that logical is false.

So if the true value and the false value are the same type of thing, it's pretty obvious what it should return, right? So in this case, it's pretty obvious that this should return a character vector. And if I replace these with numbers, it's pretty obvious that that should return a vector of numbers. But what happens if you combine them? What should that return?

Well, currently what it returns in dplyr is an error. And a lot of what I've been thinking about lately is, is that the right thing to do? Like, what should you do when you combine these different types of vectors?

And in particular, this leads to one really annoying thing with this function: you often want to do something like this. Here I'm saying if the value is greater than 0.5, just use the existing value, otherwise replace it with a missing value. And if you do that currently, you get an error. And that is because this missing value is a logical missing value.

And what you probably have no idea is that in R there are actually four different missing values. There's `NA`, which is what you use all the time. There's `NA_integer_`, there's `NA_real_`, which is the missing value used for double vectors. You'll notice it's called real again for horrible historical reasons that you have no interest in learning. And then finally you've got `NA_character_`.

So what dplyr currently forces you to do is, if you want to use dplyr's `if_else()`, you're kind of forced to learn about all of this, you're forced to learn about this theory about missing values. And I think, you know, learning about the theory of missing values is kind of fun and interesting, but I certainly don't believe that everyone believes that, and you certainly shouldn't be forced to learn that before you can use this useful function.

So what I've been thinking a lot about is, how can we make this more straightforward? And I think the principle here is that—the one thing I am certain of is that there should only be one principle that you have to learn, not one principle for `if_else()`, not one principle for `c()`, not one principle for another function. And so I think what you should get here is, if you have different types here, it should ideally use the same rules as the `c()` function.

With one caveat, and that is the `c()` function in base R, as I hopefully showed you earlier, is basically crazy. It is very, very difficult to predict what it is going to return when you start combining these more complicated things. So in the vctrs package we have this `vec_c()` function which hopefully behaves like `c()` but is a little less crazy.

So in this case, if you use `if_else()` and you want to have integers and logicals mixed into the output, then we can just apply these usual rules, these simple rules for atomic vectors. And when we combine an integer and a logical together, we get an integer. What happens if you combine a factor and a character together? Well, currently that gives you an error.

And whether or not that is the correct behavior, when I created this, I was like, yes, you should be strict. If you try and mix a character with a factor vector, those are clearly two different things, there should be a complaint, you should force the user to make that decision. That's like Hadley as the programmer. When Hadley as the practitioner sits down to do some data science, I'm like, it's a factor and a character, just merge them together for me.

So I don't know whether this is the correct behavior or not, but what I really do believe is that there should be one principle that is applied systematically everywhere rather than five different principles which get applied in different locations. I don't know if this is the correct behavior, but there should be a correct behavior that gets used everywhere.

Okay, so to kind of summarize these three different parts of the talk, what I think about a lot as a programmer, as someone who creates packages that are used by other people, is how do I make functions that give you useful error messages when you use them incorrectly? Because I am not there in front of the computer with you. I can't kind of interact directly with your code, with your data and say, oh, you've messed this up, oh, you should have done that, maybe work three steps back and do this a little bit differently. I need to think about how do I write code that gives you useful error messages, that gives you useful data that you can use to fix your data analysis or improve your data analysis.

And one tool that has been really useful for me is thinking about the types of functions. Like, what sort of thing does this function work with? Does it work with a data frame? Does it work with a vector? Does it work with an integer vector? Or does it work with a factor?

And then particularly when you start working with functions that combine different types of vectors, most particularly the `c()` function, what are the underlying set of principles that determine what type of thing you should get when you mix two types of input? I think that's more important. Like, the more you move along this continuum towards the programmer, the more important that is.

But I think even when you're a practitioner, thinking very broadly, not about exactly what are the values this function's going to return, what exactly this function does, but what are the shapes of the input and the output and how can you plug them together to solve a complex problem with small, simple functions, I think is important.

So if you would like to refer to this talk, again, I have put it up on this link. The main things I think you should take away from this talk: if you want entertainment, I highly recommend watching the full video on these doors. These are called Norman doors in honor of Don Norman. Doors that look like you should pull them but you have to push them. There are some Norman doors at the entrance of this hotel if you'd like to experience them in person.

I'd also highly recommend this talk from Destroy All Software.

If someone ever mocks you for using R because they’re like, R is this crazy language that doesn’t say anything, watch this talk and then you’ll be like, wow, JavaScript, which is one of the most popular languages today, is just as insane as R in different aspects. So if you ever need ammunition when people mock you for using R because they’re silly, tell them you should watch this video.

If you’re interested in the theoretical ideas that I’ve talked a little bit about today, I’m writing about them in this vctrs package. If you’re interested in more on the application, like what are these hierarchies of types—this is still theoretical, it’s less theoretical than this—but you can look at the vectors chapter in *Advanced R*, which I’ve been working on lately.

I’ll just quickly show you that if I was connected to the internet, which I’m not going to do easily, so I will not show you that. But the link is to the second edition of *Advanced R*, which I’m working on at the moment. The goal of *Advanced R*, again, is to help you move along this continuum from practitioner to programmer, to explain how R works not as an environment for doing data science, but as a programming language.

So if you want to understand a little bit more about the theory underlying R—and again, I don’t think you should be forced to do this, but I think it is useful to understand more about the theory because it will help you write more correct code the first time—take a look. This work-in-progress second edition has literally a million times more diagrams than the first edition, lots and lots of pictures, because I think pictures are a really useful way of helping understand what’s going on without diving into all the details.

You can, of course, dive into the details if you want to, but hopefully the pictures give you a good high-level overview of what’s going on in R again. And I hope you appreciate it. Took me like 15 minutes to create this recursive screenshot. So all of the slides are up at bitly/everydayfunctions. Thank you.

I’ll be joining—oh, brilliant. Hello, everybody. I’ll be joining on stage for this part. Before we begin, I would like to invite you to ask your questions via this link here. So it’s dsc.network/Q/Tesla with a capital T.

Please ask your questions via this link. And until you do, I have the first question for Hadley here. And considering that this is quite a riveting talk and covers a lot of topics, what led you on this path as a data scientist now with creating these packages, Cliff Notes version, let’s say?

So I think when I think about what led me to this stuff, I still remember when I was an undergraduate, I majored in computer science. And I still vividly remember the first time I started using R. I was like, this language is crazy. I have no idea how it works.

And I think a lot of computer scientists and a lot of programmers sort of stop there. They’re like, this is weird and horrible, I’m going to use something else. But for some reason it really intrigued me as a programming language. It is legitimately different to most other programming languages in use today.

And there are certainly some weird quirks and obvious mistakes in R, but there are also a lot of really deep and brilliant ideas that make it a really, really good fit for data science. And it just got me interested in that, and then ever since I’ve just been trying to dig deeper and deeper and deeper. Why does R work the way it does? How can we make it better? How can we reinforce the good parts? How can we make the bad parts go away?

Well, I’m sure as with many in these rooms, that was the case. Okay, so I have my first question here. What is your favorite package outside the Hadleyverse?

So I can barely bring myself to say the word Hadleyverse because it sounds so overweeningly arrogant. So I prefer the word tidyverse. First of all, because it’s not about me. There’s a bunch of really great people working collaboratively on these packages.

But what are the packages? I don’t know. So first of all, if I’m going to recommend packages, since I don’t do data science that much, I don’t know if my recommendations are that great. But a few that just come to mind, like the ggrepel package. Also, since I can’t use the internet, my brain is half disabled, so I’ll try and do that.

But how many of you have heard of ggrepel? Okay, ggrepel basically, when you’re trying to label a scatter plot that has 100 points on it and you label it and all the labels are on top of each other, ggrepel automatically places the labels so they don’t overlap, which I think is really, really neat. And I’m going to try—oh, hi, Wi-Fi, there we go.

Okay, perhaps we can move on to the next one because we have quite a few here.

Sure.

But yeah, see, shared universes are quite a thing these days, aren’t they? So another question from Yihui Xie: isn’t it easier to use Python rather than R?

If you already know Python, yes, I 100% agree that it is easier to use Python for data analysis than R. I do not, however, agree that Python is easier to use. One thing—and I’m probably going to—I saw one little example. I’m not very good at Python when I try and recreate this from memory.

Like computing a mean in Python, you do something like—just please excuse me if this is—you do like `np.` something like this to—whoops, you don’t put semicolons at the end. That’s something like how you compute a mean in Python. Hopefully in the general ballpark. Whereas in R you do this.

And I think this kind of shows a little bit the difference of the heritage. Python is a programming language, and in programming languages you want to be explicit about all of the things you’re importing into your current environment. And then you think Python is an object-oriented programming language, so you often think about methods of objects.

Whereas R, as well as being a programming language, it’s also this interactive environment for statistics. So you get `mean` right out of the box. The other thing that drives me insane in Python, and I filed an issue in the Jupyter notebooks about this, is that whenever you have a floating-point number in Python, it prints out all of the digits. I’m just like, I mean, R just prints out like six digits, which I think is too much.

And I know some people really don’t, and tibbles now—some people really hate this, but I think this is a good idea. Tibbles only show you like three significant figures because after three significant figures it doesn’t really matter. It doesn’t matter because there are always more sources of variation in your analysis than—you’re getting—the adding extra precision to your numbers is meaningless because there’s way other more important things you should be worrying about.

Thank you for this. I have another one on this, let’s say, thing. Why not just use Java?

I don’t even know where—Java. So one of the things—I’m not even going to try and write Java code, but I think I’m just going to show you a little snippet of—I think the thing that is so beautiful about R is the concision it gives you in expressing: I want to take this `mtcars` dataset, I want to group it by cylinder, and then I want to summarize it to compute the number of observations and the average miles per gallon.

Like this concision, you can read this as a sentence, right? Take `mtcars` and then group it by cylinder and then summarize it. This is the thing that makes R both incredibly beautiful, I think, and moderately horrifying. This is the thing that makes R different to every other programming language, every other popular programming language today: the ease at which you can abuse the language for good.

And particularly here, right? When I say `mpg` here, the thing that’s important about this `mpg` is it comes from this dataset. We’re using a different set of rules to look up values inside this expression.

And that makes R, on the spectrum of programming languages, it makes R very succinct for data analyses, which is really important because you’ve got that interactive conversation between you and the computer and you want the computer to get out of your way as much as possible. You want to get your idea, the ideas in your head, into the computer as quickly as possible. And that concision is really, really important.

And because you’re in that interactive context, you can tolerate some ambiguity. Other programming languages, or basically every programming language ever, require you to be more verbose and more explicit, which is great when your code is being run outside of your control.

This is what makes Python, on average, a little bit more suited for production, because you have to be more explicit. But at the same time, it makes data analysis, interactive data science, a little less fluid because you don't have this ambiguity; you have fewer opportunities for a conversation between you and your computer.

So I think this is what makes R so great: the fact that you can create these domain-specific languages for visualization, for data analysis, that allow you to write so little code, as little code as possible, and express pure data science ideas as purely as possible.

And I'll have one final question for you. Are there any other metrics when talking about what makes a good function or a bad function? Are there any other metrics that we can measure it by, like reusability or something like that?

Yes, there definitely are. Can I tell you what those metrics are? Maybe I can take a stab. So when I think about functions, I tend to think about three things.

First of all, you want your function to be correct, right? It should do what it says it's going to do. If your mean function does not correctly compute the mean, nothing else matters. So correctness is the first metric.

But then I think the next metric is: Can you understand what the function is doing? Does it elegantly express the intent of the function so that when you read it, you can understand it?

And I think that's really important because if you can't understand what the function is doing, when you later on go to change it because demands have changed, what you need that function to do has changed, the chances of you correctly making the change are very, very small.

And then finally, after that, I think ideally you want a good function to be performant, not in any absolute sense, but it should be fast enough so that it's not the bottleneck in your analysis.

So I think when you look at the tidyverse as a whole, it is sometimes but not often the fastest in terms of computational performance, because while that's important, what I tend to spend more time thinking about is: How can we optimize getting those ideas out of your brain and onto the computer? Because certainly, in my experience, that tends to be the biggest bottleneck.

So I spend a lot of time thinking about expressiveness and how you can communicate through your code. How can you write code that other people understand? Because one of those other people is going to be future you.

Because in six months' time, if you are like me, you have absolutely no idea what you were thinking when you were writing a function. And so you have to re-read your own code as if it has been written by a stranger, or certainly I do. And so being able to express your ideas clearly is really, really important.

So I think that is what you should focus on when you are starting out in data science: focus on expressing your ideas as clearly as possible. You are not going to be able to do that off the bat. Just like when you write a report, when you communicate with other humans, the first time you express your ideas, it's not going to be the best.

You're going to have to write and rewrite and re-re-re-re-re-rewrite until you get to something that clearly communicates its intent. You don't always have the time to do that because you've got some deadline, you've got something you need to do today, but spending that time thinking about how you can rewrite things to be clearer, to communicate better, I think is really, really important.

Brilliant. Unfortunately, we ran out of time for questions. I still see some here, so I would like to invite you to talk to Hadley during the breaks, as of course there are some very good questions here.

Now, before we go to the break, I would like to thank Hadley here for his keynote talk, and on behalf of the conference, I would also like to give you this certificate of appreciation. Thank you.

Thank you.
