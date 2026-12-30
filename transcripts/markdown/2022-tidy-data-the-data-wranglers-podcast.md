# Tidy Data

Hello and welcome to The Data Wranglers, a conversation about the latest trends in data engineering, hot takes, and insights on the data industry. I am your host, Joe Hellerstein.

And I'm Jeff Hammerbacher, and I'm excited to have Hadley Wickham on the podcast today. We're going to talk about data science tools and also quite a bit about tidy data. So, Joe, what have you been keeping tidy lately?

Well, you know, it's funny you ask, Jeff. If you can see me, if this is on video, I have my maybe monthly COVID haircut, which is to say I go out on the porch and I have this hockey puck thing and I like zip my head with it and, you know, it's pretty good. I kind of like the tidy hair thing. It's working for me. So I hope this is all on point today as we talk to Hadley and his leadership on things like tidy data.

So that does bring us to our guest. Let me introduce him properly. Hadley Wickham is the Chief Scientist at RStudio. He's an adjunct professor of statistics at the University of Auckland, at Stanford University, and at Rice University, which is a lot of masters to please, so that's impressive. He must avoid administrative work at all of these places very assiduously.

Hadley is well known for building computational and cognitive tools that make data science easier, faster, and more fun. He's a stalwart figure in the R community and we're super happy to have him today. Welcome, Hadley.

Thanks for having me. I have to say the art of being an adjunct at multiple places is having like absolutely no care whether you continue to be an adjunct or not, and whenever they ask you to do anything you just say, “I'm not interested. You can stop me. I'm happy to resign my adjunct position.” And then no one's called my bluff yet, so.

Well done, sir. That's a relatively ideal academic appointment then, from my experience.

It doesn't pay too good, but, you know.

Yeah, there's the drawback, but.

So, Hadley, we have listeners from a variety of backgrounds and so I thought to kick things off, for those who are less familiar with R, what is the tidyverse?

So the tidyverse is basically a collection of R packages or libraries for doing various parts or helping out various parts of the data science process. So the individual packages kind of evolved for a long time independently, like ggplot2 for visualizing data and dplyr for manipulating data. And you know, after working on them for quite a few years I kind of realized, oh, actually all of these things kind of like fit together and it would be good to have a name for them.

And people had already started using a name for them which they called the Hadleyverse, which I can barely say with a straight face and I could certainly never like promote. So I really wanted to also come up with a name that didn't sound like so self-aggrandizing. So the idea of the tidyverse really, you know, collection of packages that share some kind of, you know, deep philosophical ideas. So the idea like that once you've learned one of them, picking up the next will be a little bit easier because there's a bunch of shared structure and ideas and philosophy.

Makes sense, makes sense. So you're one of the leading advocates in the data science community for data hygiene and this idea of tidy data. So, you know, it's awesome to see the success you've had in kind of galvanizing a community around what others might think is a pretty dry topic.

And you know, honestly, as a database guy coming from the relational database world—my first job was working for IBM on relational database infrastructure—it's really heartening to see somebody like you from the stats community come forward and explain concepts of normal forms and sort of relational operations to statisticians. So maybe for our listeners who come from a mix of backgrounds, you can tell us what you think of as tidy data and why it's important, why they should know about it.

So tidy data is basically just a way of structuring your rectangular data where you put variables in columns and then your rows become observations. And that's basically it. If you do that then your life becomes much, much easier because now you've got this consistent way of recording your variables and your observations and then hence all of the tools you use, you're not kind of constantly fighting to get the data into the form that that specific tool wants. You've just got this standard form that pretty much everyone can use.

So let me stop you right there and just for the benefit of our listeners, so to repeat, you said rows are observations, columns are variables.

Now, if you want to get more precise than that, it's like really hard to define exactly what a variable is or exactly what an observation is, but generally, you know, if you've worked with data a little bit, your basic conception of what a variable is, an observation is, is sort of enough for you to be able to use that.

So coming from the world of stats though, like what would have been the alternative? What did people do when they didn't do every row is an observation and every column is a variable?

I mean, basically anything, anything you can imagine basically and many, many things that you could not imagine. It's sort of amazing, you know, I mean, basically people collect data in the way that is most convenient for them to collect. And you know, when you do tidy data or normalized data that often produces a lot of duplication. And typically when people are recording data they want to eliminate that duplication as much as possible, you know, typically by putting like values in variables and spreading things out kind of much wider than you'd normally want in a tidy form.

And I think really both, like in some ways I think kind of both statistics and, you know, the database community have actually failed to communicate to people, like to teach people, like if you actually want to work with data, like it doesn't really matter how you collect it, but this is the form you're going to want to get it into to actually work with it.

I think statistics has got like a little bit better at touching on some of this, but still like, you know, in the stat 101 class you like learn how to do a t-test which, you know, whatever, but your life would be much better if you learned actually how to like collect data and then organize it into a form that you could then work with later on. It's a sort of weird blind spot, I think.

So one of the things I love about tidy data is not just because it's good for your data, but particularly when you look beyond relational databases where a certain organization is sort of, you know, you're pushed to model your data in a particular way by that formalism, when you get beyond that into these other tools, I really like how tidy data provides a social contract amongst the tools.

And so it's not just about the data itself, but I remember back in the day when I, in tools I won't mention, but I wanted to go from a between-subjects analysis to one with repeated measures, I had to completely reshape my data for the tool to even allow me to run that analysis. And so the idea that the tools can expect a certain format that allows a level of operability that you've explored in the tidyverse and elsewhere, I think is really valuable in just enabling much easier data science workflows.

Yeah, I think that being forced very early on, like picking your data structure because of the analysis you think you want to do or the visualization you think you want to do, that's just, you know, I think that does not lead to good like science because you end up making these decisions far too early before you even know like what you might want to do. And then by the time you get to that point and you're like, oh, actually this isn't what I want, you're like trapped in this format that would be really painful to get out of.

So I want to share a little story I had, team teaching data science with a statistician, with a colleague at Berkeley, who shall remain nameless, and I gave a lecture to the students about tidy data and about relations and how they relate to things like, you know, other ways of representing data. My stats colleague afterwards told me how surprised they were that the lecture was so interesting because of course, they said, they were trained with mathematics and in mathematics we have matrices. To which I responded, well, I think set theory is part of mathematics and, you know, but I'm curious, like a lot of statisticians aren't coming from the world of linear algebra and matrices and tidy data, is that a matrix or not?

It's not, and to me I think one of the distinctions in some ways between statistics and data science is that statistics is kind of about matrices and data science is about like data frames or tables or whatever you want to call them. Whenever you end up doing any kind of statistical model, you've got to go from that data frame into a matrix. All of the math is in matrix, but that process of going from the data frame to the matrix I think is really, really important. I mean, that's basically all of feature engineering. And if you're just thinking on that very end part, “I've got a matrix,” you miss out on a bunch of other really important parts of the process.

Yeah, I like to talk about how there's linear algebra and relational algebra, and you need to know both, and then you need to be able to convert representations between them. So tell me a little bit: in tidyverse, when you get people into their tidy data, how do you get into and out of other stat packages?

Yeah, I mean, that's something we invested quite a lot of time in. And of course, by other stat packages, I think you also have to talk about the most popular analysis platform in the world, which is obviously Microsoft Excel. Also really, really important to get data in and out of that. So we have quite a few tools.

A few years ago, I kind of sat down and thought, well, actually, you can't do data analysis in R unless you can get your data into R, and the chances of you having a nice clean CSV are actually relatively small. The data is in a database, it's behind an API, you might have to scrape it off a website, you might have a directory that's got 400 Excel spreadsheets, each of which you need to pull six numbers out of. The way that data gets to you is just a massive challenge too.

And I think that's kind of one of the places where being in a programming language is useful, because it's very difficult to come up with just a canned set of data import routines because there's always some weird new quirk in the situations you hit. The tidyverse gives you a bunch of like, read this sheet or read this Excel or read this table, but then on top of that, if that's not enough, you can program around it. You can loop over every file in a directory, or maybe the file names actually have data in them and now you've got ways to get that data out into a form that you can work with.

Or, if you're in Excel or Google Sheets, it's not unsurprising to have important data encoded in the background color of cells, or sometimes the font style might actually be important, and giving ways to get that data, put it into an explicit column so that you can work with it, is really, really important.

So you talked a bit about being in a programming language, and I know that your native programming language that you do all your, at least public, work in is R. Maybe you can tell us a little history of the R project, just really briefly, for folks who aren't familiar with it.

Yeah, so R really came out of Bell Labs in the late '70s, I think. Really the challenge was a bunch of statisticians there, they had all these kind of Fortran scripts which would do like, here's a Fortran script that does an ANOVA, here's a Fortran script that does a t-test. And they needed tools to kind of string those together and provide more of an interactive environment so you could kind of ask a question and then rapidly get an answer.

And sort of a little bit in opposition to these kind of mainframe programming systems like SAS, where running a program on the mainframe might take you like a day or two to get the results down. So you basically wrote down every single question you might possibly want answered, send that to the mainframe, two days later you get 80 pages of output, and then you kind of pore through that looking for the one bit you need.

The intent with R was really to more have this interactive conversation with your data. So you come up with a little question, you go to the data, look at that, that gives you the next question, and again and again and again. So really this idea of creating a REPL, creating this rapid loop of asking questions and getting answers, which I think ties into the Lisps that were popular at the time, but just really different motivation from most programming languages.

Yeah, I think recognizing the value of interactive computing in contrast to the batch history that you're referring to. Now, one of the flagship projects within the tidyverse is dplyr, which provides a grammar of transformation verbs for manipulating data. I wonder if you could tell us a little bit about that and particularly maybe compare and contrast with common database languages like SQL.

Yeah, so I think I'm going to be a little bit provocative, but I think dplyr is like a better SQL. Better not in general, but better for—SQL is a massive, massive language—but kind of better for data scientists. The idea of dplyr is to identify what are the major operations that you do all the time when you're doing data science, make them like an explicit verb. Like you're selecting variables, you're mutating to create new columns, you're filtering observations. Like make each of those steps an explicit verb and then combine them together in a pipeline.

So when you are solving some data manipulation challenge, you've got a choice of, I don't know, five to 10 major verbs that allow you to solve like 90%, 95% of your problems. You just got to figure out how you string them together in a line.

Very much inspired by SQL. You see a lot of these things map pretty close to SQL, but the thing that I think one of the advantages to dplyr over SQL is that, again, it's fundamentally designed to be iterative. So if you've got a pipeline that does a select and creates some new variables and then does a filter or a group by, you can just add on the next step at the very end. Whereas with SQL, depending on what you're doing, you might have to move it up somewhere in the middle, you might have to write a subquery. I mean, SQL is just not designed to be a batch program, it's not designed to be interactive and iterative.

Yeah, the iterative piece makes a lot of sense. I agree with that. The nearest analogy in SQL to doing things stepwise is everything gets wrapped up with the keyword `WITH` and becomes a common table expression, right? But then even the syntax of it, the way you nest that is backwards, right? The `WITH`s come before the use case of them. So that makes a lot of sense for interactive exploratory expressions where you're trying to actually explore what it is you want to ask, not just what's in the data.

Yeah, I think a lot of the times with data science a big part of the problem is just figuring out, like, what exactly is the problem? Like, what question—how do I make this vague, ill-formed question in my head precise enough that I can answer it quantitatively? And that's just a lot of iteration, a lot of going down the wrong path and making mistakes and slowly kind of iteratively building up a better model in your head.

I guess another distinction that we haven't talked about yet, but we probably should, is that the data model underneath dplyr is a data frame, not a relation. Let's talk about—I think there's a lot of confusion in the world about what is a data frame. You want to?

Yeah, I mean, there's a lot of confusion in my brain about what a relation is too. Yeah, it's sort of interesting, like looking—I am by no means an expert in relational algebra. I kind of read enough to know that that was not my thing, basically. It's sort of somehow like something different in the justification of relational algebra, like the purpose of it versus a data frame.

And I think there's, I don't know, to me I think a data frame again is this rectangular structure. The thing that makes a data frame fundamentally different from a matrix is that each column can be of a different type. Like if you've got a matrix, it's normally numbers, but it could be strings or whatever you want to put in there. But on a data frame you can have a column that's a string, you can have a column that's a number, you can have a column that's something else. And again those columns are kind of connected by the rows, which are typically observations.

And that means you can't—transposing a matrix is basically nothing. It doesn't really matter, it's just whatever convention you want to pick. But you fundamentally cannot transpose a data frame because then you'd end up with rows that have different types in them potentially, which just doesn't work.

Now, some data frame libraries absolutely have the verb called transpose.

Yeah, and R does too, but I don't think it makes any sense. I mean, you can sort of—or it transposes it into something that's not a data frame, which is also fine.

And I think you've got this, like when you're putting a data frame into JSON, there's this sort of, do you have a struct of arrays or an array of structs? Basically, which way? Is it a row-based data frame or a column-based data frame?

Different data structures are good at different things, but I think for data science, by and large, your data is kind of static. It's not constantly changing. It might be changing every hour or every minute or every day; it's not changing every millisecond.

What you really want to optimize for is, how do you compute the mean of a column or something like that? It's not how do you make sure you can collect the data as quickly as possible, it's how do you work with that data and compute on that data. And having all of that data in a column so it's contiguous in memory just makes everything so much easier and faster to compute with.

Yeah, I'd throw it back to Joe and ask—I'm interested in his take. How do you distinguish between a data frame, a relation, and are they both tables? How would you respond to that?

So we did actually write a paper about this. Aditya Parameswaran and Devin Petersohn and myself and others at Berkeley wrote a data frame paper. We had to go back into the history of it, actually, which goes back to the S language, which I believe is the predecessor of R, and that's where the data frame was defined.

And by that definition, it is a matrix-like structure in that the rows are ordered, which is not true of a relational table, which is just a set of rows. And the columns, of course, are ordered and typed, as you say, Hadley, which is not true of a matrix, right? In a matrix, all the cells in the matrix are the same type.

So on the flip side, data frames are trying to do both matrix and relational things. So they let you do stuff like transpose, and to me that's the biggest distinction, because when you transpose something that had columns that were different types, what do you get? And the answer is, well, you have to guess. Now you have new columns which used to be your rows, and you have to guess the type for each one of them.

And I think almost every data cleaning system has a type guessing or type induction routine built into it that says, okay, I don't know what you're giving me here, but I'm going to try to figure out the type of every column. And you do things in data frames like transpose and then transpose back, and actually the types don't come out the way they started in most of these tools. So mathematically, data frames are not very satisfying because they're not closed under things like doing transpose twice doesn't give you back what you started with.

So they're sort of in that middle ground, and the way I like to think about it—and I'd be curious to get your feedback on this, Hadley—but data frames exist for the cases where you're in between. So you're not a matrix right now, you're not a relation right now, you're trying to get to one of those states, and you need something flexible. You need a data model that's flexible enough to say, I know you're kind of a mess right now, but you're moving in the right direction. So that's what I view data frames as being good for.

Yeah, interesting. A lot of the use cases I see for data frames I think still sit pretty squarely in that relational world. So yeah, I think it's interesting to think about the flexibility there, even if it's unutilized flexibility.

Yeah, it's interesting because I think of data frames as being like the useful bit of the relational model, because very few people really understand the relational model, right, and what a relation actually is, and kind of use that. Maybe you disagree with that, but I don't know.

I mean, I think a lot of our listeners are probably very comfortable with SQL and relational data modeling. That's a very widespread skill.

Well, yeah, but do they actually understand relational algebra and what the underlying relations and the theory behind that?

Sure. I mean, if you are going to count the number of rows that come out of a SQL query and know what that means, then yeah, you understand multiset relational semantics. Any SQL head knows what's going on.

Well, I mean, I'm sure they know how to do, like, `SELECT COUNT(*)`, but what happens when you join tables with duplicates and then you count the result?

Okay, yeah, that's something I've been thinking about lately because I think we're going to change the join semantics in dplyr away from the SQL view of, like—I mean, at least I think about joins in SQL as a Cartesian product and then a filtering. And so if you have duplicate keys on the left-hand side and the right-hand side, you end up potentially with an explosion of rows.

And while that can be useful and you can do really powerful things with that, my belief is 99% of the time when that happens while you're doing data science, it's actually a mistake. And it's very easy to accidentally duplicate rows of data and kind of fool yourself that you've got more data than you actually have.

And if you're really unlucky, doing that, it's possible that that Cartesian product kind of increases the number of rows, and then because you're doing it in a join, you lose some rows. And if you're really unlucky, those two things perfectly balance out and you end up with a data frame that has exactly the right number of rows that you expect, but the rows in there are not the rows that you expect. So I think we're taking some little steps to at least warn, I think, when that happens in dplyr because it seems like a common problem.

I've certainly seen this error case among my own students, and I think in their case profiling, visualizations, and inspection of the output is certainly one important line of defense against joins that weren't well understood or sufficiently understood when executed.

This is one of these things where if you're coming in one direction versus the other, the vocabulary and the ideas you bring along are just different. So if you're coming from the SQL world, you probably know about keys and foreign keys, and you know that if you're joining on a key, then you're not going to get these duplicate issues.

If you're coming from the messy data world, you might not even know if you have keys because you never saw this data before and no one was enforcing that there has to be a unique key on each row, right? And so inevitably, as you say, Hadley, you might think that your join is going to do one thing, but it turns out there were duplicates and you get all this kind of explosion of duplicates.

So even the error messages you might want in the data prep world or in the data frame world might need to be different than you'd have in a nice tidy relational database. And it's sort of, I think what I love about your work is the end goal is to have tidy data so that your statistics are meaningful. And it's kind of like where your data is coming from and how you're going to get to your end goal dictates some of the tools and tripwires that you have to worry about.

Yeah, and I think the other thing that's just really tough with the vocabulary is all of the, like, relation, table, frame—they're all such generic words that everyone imbues, like your discipline imbues very precise meanings to them. But as soon as you start talking to people outside your discipline, you can say one thing that means something perfectly precise to you and they hear something else that means something totally different but very precise to them, which makes this whole thing challenging.

Well, I'm going to sidestep the long tradition that statisticians and computer scientists have of picking different labels and then bickering about them, and instead shift gears a bit at this point and point out that Hadley's also made really valuable contributions to the field of data visualization, a topic after my own heart, and particularly through the ggplot2 library. So, Hadley, can you tell us a bit about how ggplot came about and perhaps what the future holds in store for it?

So I think ggplot2 really came from the same places as dplyr, which is kind of me doing data analysis and getting frustrated with the results. So ggplot2 really started while I was doing my PhD, where I was helping PhD students from other departments analyze their data. And I was really into visualization, like read all the Tufte books, read all the Cleveland books, done all the kind of standard things that someone who was into visualization at the time would have done.

And you know, I'd get a data set and in my head I could very clearly kind of picture: I want to put this on the x-axis, put this on the y-axis, draw a line, put some points here, break it up by this variable. And then getting that vision out of my head and into reality was just really, really hard. It just felt harder than it should be.

There's a lot of custom programming involved where it just felt like to me, I just wanted to say, like, you know, this is what I'm thinking, this is how I'm picturing this plot. You're the computer, go away and do it.

And at the time I'd also been reading *The Grammar of Graphics* by Lee Wilkinson, and I got to meet him a couple of times. I was like, this book has been written for me. I love the ideas in this book, I want to go and use it, and there's no software.

So I was like, let's—yeah, exactly. I think I found there was something you could buy that was like $150,000 or something, and I was just like, nah.

And so, you know, of course I changed it a little bit in the process of going from *The Grammar of Graphics*. I think some things were improvements and some things were just because I didn't really understand what was going on in the book at the time.

But I have to say one of the things that the book absolutely does not make clear is one of the hardest parts of visualizations is generating legends and nice axes. *The Grammar of Graphics* makes everything else easy because you've just got all these nice little decomposable components, and then you come to making a legend that people like and it's in the right place in the plot.

I remember reading that quote from you some years back and I felt you were talking directly to me. It's like doing some pure mathematical transformations of these beautiful things with the geometry of marks, you know, people ooh and ah, and it's relatively easy, and just picking the right labels and points for axes and a nice legend layout. It's just so finicky getting that right and having it do that in a way that generalizes, so treating it as an algorithmic problem, not a one-off design problem. Surprisingly difficult.

Oh, yeah, yeah, it's the classic UI dilemma.

That's right. Blog posts on the evolution of Google Maps and Apple Maps and how they did labeling—I don't know if you guys have seen this—and when you see it over time and the refinements they do, it's remarkable. But if you look at any one state of it, you sort of go, yeah, that's a map.

Yeah, no, and this is a place where cartographers have been struggling for centuries at doing some similar concepts, right? And then when you move into an algorithmic regime and you have to work nicely on things you haven't looked at, I really appreciate the challenge that those folks and other mapping teams are grappling with.

Yeah, and I think it's sort of a fascinating set of problems because then how do you even tell? Not only do you have to do it, but you have to figure out some metric to assess whether or not you've done a good job so you can tell if you've accidentally made it worse or not. I mean, it's just, yeah, it's a really surprisingly challenging domain.

So, Hadley, over the years I know in addition to ggplot you've played with other experimental approaches like ggvis, which was more browser-based. But I imagine ggplot is so successful—and really, I mean, it's tremendously successful in its uptake—that I wonder, does this become a straitjacket to innovation? Or how do you approach that issue in terms of what might come next in visualization versus not disturbing the really successful workflows that people have in place?

Yeah, that is absolutely a challenge. And it used to be that I could sort of be like the young maverick, just breaking things left and right and, you know, really experimenting and trying out crazy things that couldn't possibly work.

And you know, now because of that success, there's literally millions of people who use ggplot2, and that makes it very difficult to innovate because even now, like fixing bugs, you'll fix some bug that was just so obviously wrong to you, it turns out that someone accidentally depended on that behavior and now you've broken their plot.

Or several years ago I decided—it used to be that ggplot2 centered the titles above the plot, and at some point I was like, that's hideous, I'm going to change that to left-align them. And that made a lot of people unhappy that their titles are now left-aligned.

So I think now the challenge is really, when we embark on some new project, how do we kind of carve that out? And there's this constant tension that I think ideally we want to be the people who create the successor to ggplot2, like we want to be our main competitors.

And then when you're designing a new system, some of it is thinking about how do we get people off the old system onto the new system. It doesn't matter if the new thing you design is five times as good if people have to forget everything they knew about the old system. Or maybe if it's 10 times as good they'll be willing to do that, but if you can only come up with something twice as good, people aren't going to be willing to have to relearn everything from scratch.

So there's now this constraint to, you know, what's the kind of balance between the improvement we can generate versus how different is this new system going to be? I think that's not something a younger Hadley ever considered, but I think there's now something interesting that we think about, an interesting challenge: when you've done good work, how do you help people move off that onto the stuff that you think is better?

Yeah, certainly working with one foot in the enterprise world, understanding the pain, the deep importance of migration, but yes, sometimes stands in the way of more unconstrained innovation or that sort of the fun running around and maybe breaking more things than one should.

Yeah, and there's also this certain kind of—I think you need a little bit of good arrogance that, like, I believe changing this default is the right thing for you. You're going to hate this in the short term, but I genuinely believe it is better for you in the long term.

That is a really, I guess, that's a really challenging thing to know and to accept: I'm going to do this thing and I know people are really going to dislike it, but I think it's the right decision and I'm willing to spend some of my social capital on that, and I'm willing to get a bunch of angry tweets about it because I think this is really important.

But now being very careful to kind of do that deliberately, not accidentally, and sort of think about how do you spend down a little bit of the community goodwill and the goodwill you've generated by creating good software. How do you kind of trade that, helping people go through a little bit of pain to hopefully get somewhere better?

For what it's worth, I'm a strong proponent of the left-aligned titles as well, so I got you back there. And all of us, the three of us, I think have sort of come up in an age where initially data science tooling kind of felt like the Wild West and there was a lot of roll your own, and now we have pretty mature tools for data transformation, data visualization, model fitting, etc. So I'm curious, in your view, is there something next on the horizon for data science tooling that the current crop of tools doesn't meet?

I mean, if there was I'd be compelled to be working on it. So yeah, there's nothing kind of obvious to me.

It still feels like, I mean, it's sort of felt for a while, at least within the tidyverse and R, like it's absolutely not a solved problem, but most of the problem now, like there's a lot of good tools, they don't always fit together kind of perfectly. There's a lot of rough edges and little special cases you need to memorize to get good at them, and people just don't know about the tools.

How do you teach people? Sometimes people come to me with a problem that they've been banging their heads at for days, and I'm just like, well, you need this function that already exists. And that is it. I tell them the name of the function and the problem is solved.

But how do you scale that up? How do you help people find the answers to problems they don't know the names of? Because a lot of it comes down to this, you know, I think you build up this library of patterns in your head and you can just recognize, oh, that's an instance of blah. Maybe I don't know exactly how to solve that, but I know it's called blah and I can go away and Google it.

And how do you help people build up that vocabulary? How do you help them learn the functions that might be useful without trying to force them, like, you know, this function is really incredibly useful like one analysis in a thousand or something.

And how do you balance, does everyone need to learn that function even though they're not going to be that useful, but when you need it, it's going to be really useful? How do you balance all those issues?

I think discovery is indeed an important issue, and I think the other is just sort of appropriate use of the tools that are there. I think we've all seen well-intentioned fledgling data scientists go off the rails either in terms of data transformation, modeling decisions, and certainly a fair share of head-scratching visualizations. So I always get curious how some of that opinionated design approach might carry over into tools that are hopefully opinionated about how you're using them.

Yeah, it's a really fine line because you want to help steer people towards the right path, but, you know, obviously as tool designers we don't know every possible use case that this is going to be applied to. And this thing that might be obviously bad to you today might actually be useful for someone else in the future.

There are pretty few things where I'm like, “Over my dead body that this will happen,” and the only thing that really comes to mind is dual-axis, completely independent y-axis. ggplot2 will never have that because I just don't think it ever makes sense. While accepting, of course, in some scenarios it does and some disciplines really absolutely depend on that, but at the same time, no. You create some other software to do that; it's not coming into my house.

So we've talked a fair bit about usability for data scientists and kind of keeping data science on the rails. I want to poke a little bit at this question of data engineering, which is the theme of the podcast, and hear especially our RStudio experience about does R get used in production environments where data is getting pumped through every day, and how do you see that happening, and how does it compare to other tools that folks are using for productionizing data pipelines?

Yeah, it absolutely does. There are big organizations who have built their data engineering pipelines in R. It's totally possible, and mostly using the same techniques of isolation and containerization and APIs and JSON and all the kind of stuff that you do in Python as well. I think it's possible; I think it is a little more challenging for, I think, three reasons.

So I think the first reason is that R as a programming language is vastly more flexible and dynamic than Python, and you can do all sorts of insane things in R that you cannot do in any other programming language. And it would be awesome if we could just remove that insanity from the language, but that insanity is also what makes ggplot2 and dplyr possible and why they have such fluent interfaces, in my opinion.

So that's kind of a pretty intractable problem. The language is just more flexible and it's kind of bigger, and the core language is quite a lot bigger than Python, which makes it harder to reason about and understand the edge cases.

I think the second problem is optimization. Optimizing R is an incredibly challenging problem.

The second problem is data scientists using R tend to have different backgrounds to people using Python. They have less formal software engineering training, less computer science knowledge, absolutely fantastic domain knowledge, but understanding how to write code that runs day in, day out without erroring or only creating useful errors for days or weeks at a time, that's just not something in their skill set.

And so there is just a difference in mindset when you're writing exploratory data analysis code to writing production engineering code. And I think you have to embrace that in Python to some extent as well, but Python just has more of an engineering mindset baked in.

And then finally, the community in R does not contain so many software engineers. Because there aren't as many people putting R into production, the tools aren't as mature. And I think that hope is really in RStudio because we're a company that has money; we can hire engineers to help make that tool on the R side much more natural because it's not going to organically bubble up from the open source community or into the open source community like it has in Python.

And then sort of one of my interests is how do we help our data scientists get better at software engineering? They're never going to become hardcore software engineers, but how can they learn the really important bits and put those into their everyday life, or even just understand what the different tensions are and why this thing that makes sense for you might not make sense in a production environment? Just having that ability to see through the eyes of an engineer I think is really interesting and important.

Thanks, that makes a lot of sense. Now looking beyond data visualization and pipelines and engineering, we also like to ask something unexpected people might not know about you. So do you have, for example, a go-to fun fact to share at parties?

I don't know, I feel like I've already given out too many podcasts to give you something unique. All I can do is give you a recycled fun fact. I am really into baking and cocktails, so those are kind of my things that I like to do in my spare time.

And then I do quite a lot of yoga now. During the pandemic my yoga class moved outside, and that has just been so awesome. So I do like three yoga classes outside every week, and that has been really, really great. Even in Houston in the middle of summer it's been surprisingly great.

Thanks for joining us, Hadley. It was a lot of fun having you on the podcast. Again, we've been talking to Hadley Wickham, the Chief Scientist at RStudio.

If you have a question or topic that you'd like us to tackle, reach out to us at datawranglers@trifacta.com. And as always, make sure to review and subscribe to The Data Wranglers wherever you find your podcasts.

The Data Wranglers podcast is brought to you by Trifacta, the data engineering cloud. On behalf of Joe Hellerstein and the whole team, thanks for listening. I'm Jeff Hammerbacher. See you next time.
