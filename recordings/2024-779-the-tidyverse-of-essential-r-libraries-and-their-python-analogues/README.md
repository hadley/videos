# 779: The Tidyverse of Essential R Libraries and their Python Analogues

**Jon Krohn:** Hadley, welcome to the Super Data Science Podcast. It is a surreal experience for me to have you here. I have seen you in person. In fact, we have seen each other in person. I'm sure of this.

Let me tell you these stories. I didn't tell you this before we started recording, so you're getting this on air. Circa 2014 in New York at an O'Reilly Strata Hadoop World conference, you did some kind of hands-on training. It might have been a half-day training. It used the flight times data set. Does that all track?

I did that. I was in the audience for that. Then a couple of years later, in 2016 at the Joint Statistical Meetings in Chicago, there was an announcement from RStudio that Hadley Wickham would be at the RStudio booth at a certain window of time. I walked by a couple times and we made eye contact and you smiled in a friendly way, but I was too nervous to talk to you. I didn't know what to say.

You were at that time and still today one of the most iconic people in data science to me, and I was like, what do I say? How do I introduce this? Now I finally know what to say. I've got a question to ask you. Hadley, welcome to the Super Data Science Podcast. Where in the world are you calling in from?

**Hadley:** I'm calling in from Houston, Texas.

**Jon Krohn:** Nice. It is truly such an honor to have you on the show. You were on the show in the past. Four years ago you were on the program, and that was specifically episode number 337. But at that time our host was Kirill Eremenko, and the timestamp on this is pretty interesting because that episode was published in February 2020. It was a pre-pandemic world.

**Hadley:** Very different timing, exactly.

## What tidy data means

**Jon Krohn:** All of that is past and we're almost back to normal, except that so many data scientists are working from home. Straight into the technical content, Hadley. If there's one word that is most associated with you, it's got to be tidy.

In 2014, you wrote a highly cited paper called “Tidy Data,” and you're also an author of the popular tidyverse, a collection of packages that share a high-level design philosophy. Last but not least, you have been writing a book called *Tidy Data Principles*, which is to be completed next year in 2025. What does tidy mean in the context of data and programming? What's the guiding principle? That's definitely not a question that ChatGPT would have asked you.

**Hadley:** Tidy to me is about having things that are well organized and well broken down into little pieces that you can then reassemble, like Legos. I think that's been a motivation for a lot of my work: how do you take some big, maybe vaguely ill-defined problem and then break it down into concrete pieces that you can get stuck into and experiment with and play around with and iterate towards a final solution?

**Jon Krohn:** In your “Tidy Data” paper, you draw parallels between tidy data and the principles of relational databases, specifically Codd's relational algebra. What is Codd's relational algebra? Could you elaborate on how database design can benefit statisticians and data analysts in their work?

**Hadley:** You can go and look up on Wikipedia or somewhere what Codd's relational algebra is, but I can never remember it. It's one of those very precise definitions where every word makes sense individually, but when you string them together in a sentence, it's very hard to understand what it means.

But I got into relational data because my dad had done a lot of database design for capturing data about cows in particular—about cows, yeah, for cattle breeding. And this idea of making sure that each fact, each unique fact, is recorded once in a data set rather than having it potentially either split across multiple places or recorded in multiple different ways in different places.

I think the ideas of Codd's relational algebra are important. You don't have inconsistencies in your data, but it's difficult for folks who are not trained in databases and computer science to get the idea of the algebra. A lot of the idea of tidy data was, how can I frame this in a way that makes more sense to statisticians and data scientists and people working with data?

![A speaker wearing earbuds sits in front of shelves of books and photographs. The SuperDataScience Podcast logo appears in the corner.](images/00347.jpg)

To me, it's like you've got a rectangle, and all tidy data is: you put the variables in the columns and you put the observations in the rows. And you wonder—that legitimately took me eight years to figure out. It seems so simple in hindsight, but that's one of those things that, once you figure it out and explain it to other people, it makes a lot of sense, but it takes a while to get there.

**Jon Krohn:** It takes a while even for me. My first time using the tidy data principles must have been many years ago now. It's probably a decade ago or more. But that first time wrapping your head around shaping the data in this tidy way, it is so different from the way that we're typically taught in university.

Therefore that first time doing things in the tidy way, exactly as you described, where each piece of information is only replicated once, as opposed to having a whole column where the variable name—let's say you have a binary outcome and every row of this giant table is like outcome zero or outcome one—it's so wasteful, especially if that's a string, it's incredibly inefficient. Popping over to the tidy principles where that goes away is transformative, but I remember the first time trying to melt data and, like, what?

Even when I saw it the first time, it took me a while to figure out, and I was like, “This isn't right.” I felt like I needed to change it into the way that I'm used to to even work with it.

**Hadley:** It's interesting at the moment. I run the program committee for Posit Conf, so we decide on what talks we're going to have and how we're going to arrange them. The program committee is mostly data scientists. We do a lot of organizing data in Google Sheets because it's so easy to collaboratively edit, but it's always in a tidy format.

What that typically means is you can't understand the shape of the whole program without joining three different things together. It's interesting when I share it with my colleagues in marketing who have to then turn this into the website, the way they want to put that in a Google Sheet is so totally different. There are merged cells, there are colors. It's like, I get it, but you could not compute on data in that form, but it's so much easier to look at as a human.

**Jon Krohn:** When you're in a data science company like Posit, are you able to dictate, “Marketing, you've got to do things our way, the data scientist way,” or is that impossible?

**Hadley:** It's impossible. I don't think I could dictate it. I could certainly do more to try and persuade people or help them do their jobs better, but that's a lot of work and you're fighting the fact that none of their tools think about data in this way. I don't want to have to go and create the tidyverse for marketing and the tidyverse for finance and for every other field.

We do, I think, have certainly more penetration of Quarto and other document generation tools, but there's still quite a high bar for folks who are—if you're not used to using Git and GitHub, collaborating in this way is pretty tough, even though that final product can be pretty nice.

That's one of the things I hope for the future of Quarto, is these tools for scientific documents that let you mingle text and code, but also can work with Google Docs, where multiple people can be contributing to them, you can comment on them, you can share them with the non-technical folks in your—

**Jon Krohn:** Quarto is something that we also have as a whole topic area later for discussion. It is a great tool that I think anybody can be using within data science, or amongst data analysts particularly. Have there been persistent challenges that you've faced, like technical hurdles or adoption resistance, conceptual misunderstanding? Has there been any of that over the years? With tidy data in particular.

**Hadley:** Tidy data, not too much. I think there are definitely some areas where there are such strong conventions for the field of having things that I would think want to be in a single column spread across multiple columns. There are some types of data where arranging things in non-tidy forms is much, much more memory efficient.

But by and large, I think most people have looked at the tidy data framework and, even if they don't agree with all the tools or don't use R, still find that framing really useful. I think that thought of, let's separate that out into a separate step rather than trying to make every other tool do a little bit of tidying, makes life so much easier.

**Jon Krohn:** 100%. For people out there who haven't had the tidy experience, it is absolutely worth wrapping your brain around it because once you do get used to it, everything becomes so much easier and all of the tools in your tidyverse work so seamlessly together.

It's like, I don't know, when I was a kid, you'd have some computer video games that were garbage and buggy, and you'd constantly be able to walk through walls or whatever. And then, for me, it was like having a Super Nintendo for the first time, and nothing ever crashes and everything just works. The tidyverse is like that. You get the data formatted in that way and it's smooth sailing.

**Hadley:** One of the things we've wondered about, if we were going to have a metric that me and my team were going to try and optimize, I think the metric that I want to optimize is the amount of time you spend in flow state, where you're thinking of stuff you want to do with data, code flows out of your fingers, and it all just works.

We're certainly still some distance from that perfect utopia, but over time it feels like the amount of time you can stay in that flow state, stay asking questions of the data that you care about, not like, “How do I get this thing into this other function so I can do what I want to do?”

**Jon Krohn:** Ready to master some of the most powerful machine learning tools used in business and in industry? Kirill and Hadelin, who have taught millions of students worldwide, bring you their newest course, Machine Learning Level 2. Packed with over six hours of content and hands-on exercises, this course will transform you into an expert in the ultra-popular gradient boosting models, XGBoost, LightGBM, and CatBoost.

Tackle real-world challenges and gain expertise in ensemble methods, decision trees, and advanced techniques for solving complex regression and classification problems. Available exclusively at superdatascience.com, this course is your key to advancing your machine learning career. Enroll now at superdatascience.com/level2. That's superdatascience.com/level and the number two.

## Function design and favorite R packages

**Jon Krohn:** Exactly. On that note, in a recent article about strategies in function design, you have discussed the importance of making strategic choices explicit to users. Hopefully this is ringing a bell.

Do you think that this concept of providing a clear presentation of strategies in the way that you're designing a tool or function, that that enhances the user's experience or functionality, maybe allows them to be in that flow state for more of the time that they're programming because they understand the thinking behind the strategic choices in the tools?

**Hadley:** Yeah, I think so. Framing that a little more broadly, one of the things that me and my team think about and talk about quite a lot is, how much do we want to force you to learn some new concept that's a better mental model that's going to help you in the long run, but until you learn what that thing is, the code is going to be a bit of a mystery for you?

That balance of, we want you to learn some new ideas, like this idea of tidy data. There's pretty clearly a big payoff of getting that concept into your head. Versus other times, are we teaching you some technical jargon that's really useful for us, but maybe it's more like junk to fill your brain up with?

That's one of the things we think about a lot: how much do we want to accommodate your existing mental model versus how much we want to give you a new and better mental model, possibly against your will.

![The same speaker appears on camera in his book-lined room.](images/00896.jpg)

**Jon Krohn:** Amongst all of the libraries that you've developed in the tidyverse, there's things like reshape and plyr for shaping the data and being able to have pipelines of data within this tidy framework. Is there any particular library that is near and dear to your heart that you feel like this was one that either, I don't know, conceptually developing it—you must have favorites, right? They're not all equal to you, right?

**Hadley:** Yeah, I think I have to say one of my favorites is dbplyr, which allows you to write R code, dplyr code, and then translate that automatically to SQL. One of the things I love about it is that it's a combination of this really deep technical knowledge of R that you need to make this work in terms of translating the R code, and there's no way to do it perfectly.

You cannot translate perfectly every piece of R code to equivalent SQL. There's also this, how do I carve out the biggest benefit with the smallest amount of work? I think the combination of those two things is something I really enjoy.

**Jon Krohn:** Nice.

**Hadley:** Related to that, there's bits of the testthat package. testthat is a package for doing unit testing in R. One of the things I worked on a couple of years ago was this package called waldo, which is all about concisely describing the difference between two objects.

That's a similar problem. You've got this deep technical understanding of the language and all the objects and writing C code to iterate through them, and then how do you present that to the user in a way that helps them see the differences as easily as possible? There's tension there between, again, programming and human psychology. I find that really interesting and fun to explore.

**Jon Krohn:** Nice. It must be interesting to think to yourself, well, there is clearly this need to be addressed, and it's an impossible problem to solve perfectly. How can we get most of the way there in a way that will satisfy most people? Those are two libraries that I definitely need to spend more time with. I don't think I've used dbplyr or testthat, despite my love for the tidyverse.

**Hadley:** dbplyr is also one of those things where I'm like, it seems like a miracle that it works so well. I think the thing that's fascinating to me is that it reveals, for the core data, this core stuff you do to vectors in data science, whether you're summarizing them or you're filtering them, it's basically the same code in R or Python or SQL or JavaScript. You can express pretty much the same things in every single language in a way that is surprising and interesting.

## Shiny and reactive web applications

**Jon Krohn:** Mm-hmm. That is cool. Beyond the libraries that we mentioned in the tidyverse, one favorite of mine is Shiny because it allows you to so rapidly build interactive web applications for data analysis, especially compared to any other web development framework that I've tried. I don't have much experience developing any kind of web tools, but I can very easily use Shiny to get a web application up and running for people to have a self-service dashboard that's click and point.

Do you want to talk a bit about Shiny? I think something about it is that it's now—and we're going to talk about Posit soon and the change from RStudio—but this is something that works across programming languages now, right?

**Hadley:** Yeah, exactly. There's now Shiny for R and Shiny for Python.

They're completely separate codebases, but the idea that unifies them is this idea of reactive programming. The idea of reactive programming, I think, at its heart is pretty simple. You've got a bunch of inputs to your app, things that people can change, and you've got a bunch of outputs. What reactive programming does is it automatically figures out what's the minimal amount of work to do when you change one of the inputs to update the needed outputs.

That's one of these ideas like tidy data that takes a little while to get your head around. It's quite possibly an idea you've never encountered before in programming, works a little bit differently to things you might have encountered, but once you get that idea, it gives you this incredible tool set to create apps where things just work. You don't have to worry about things updating too often, doing a bunch of needless work and making your app too slow, or failing to update, and so you've got these mysterious bugs in your app where things don't change when you expect them to, which is one of the most frustrating things to try and debug when something doesn't happen.

**Jon Krohn:** That is fun. Shiny, really cool. It allows you to spin up like that Super Nintendo game that I was describing that just works like you think it should. People don't walk through walls accidentally as they're using your dashboard that you developed in literally minutes.

**Hadley:** Yeah, it's funny, I remember talking to Joe Cheng, who wrote Shiny, very early on, and I was like, “Joe, you think R users want to make websites? You can use Ruby for that, use PHP for that. Why on earth would a data scientist want to make a website?” And now it's so obvious because you don't want to give decision makers in your organization just a PDF. You want to give them a little interactive app.

There's been so many examples of people impressing their bosses with Shiny because you can whip up something in a couple of hours that looks like a polished app, does exactly what you want. I remember a very early phone call from a Shiny user saying we saved them a quarter of a million dollars because instead of going and finding a contractor to implement a web app and a dashboard, he did it himself over a weekend. Not only is there that cost and time benefit, but also that if you as a data scientist can do it yourself, you don't have to try and communicate to someone else exactly what you want.

**Jon Krohn:** That is tough. Explaining to other people is tough.

**Hadley:** It is. This also allows you to make changes yourself. If you notice an issue or a user complains to you, you can go in and fix it as opposed to needing to be a middle person, I guess.

**Jon Krohn:** I think one of the interesting things about dashboards is if your dashboard is successful, people are going to demand changes to it very quickly. If you have a really good dashboard, that means there's going to be two or three execs in your company who now want to make a bunch of tweaks to it. If that's some weeks-long process where you've got to figure it out, then communicate to some web engineering team, that kills the whole thing.

![The speaker smiles while seated in front of the bookshelf.](images/01337.jpg)

I think with how often executives think they want a dashboard and then related to how often they actually use it, that is another strong point for using Shiny because that way you're not wasting weeks or months developing a dashboard. You're wasting hours or days.

**Hadley:** In general, that whole iteration, the more you can do to increase your iteration speed, the more effective it makes you because, again, it's so hard to predict in advance what's the thing that's going to be valuable. There's definitely a lot to be said for trying out a ton of things and seeing what sticks rather than doing a bunch of upfront planning and hoping desperately that you've got a really good mental model of the world and your idea works.

## Why use R for data science?

**Jon Krohn:** Mm-hmm. We are going to talk about, as I already mentioned, the Posit name change. We'll end up talking about Python a bit. For our listeners, if there are listeners out there who don't already use R, why should they be using it?

For me, I can give one example, which is for data visualizations, I still find I can do things way more quickly, have much more fun making visualizations in R, and get exactly what I want. There had been in the past attempts to create a ggplot-style Python library, but the one that I had been using became deprecated and harder and harder to use. It never had all the functionality of ggplot2 anyway. That's my big example. I don't know if you have big examples of why people might want to use R still today.

**Hadley:** On the topic of ggplot2 specifically, I think the best Python equivalent is plotnine. That's by a developer, Hassan Kibirige, that we've been sponsoring at Posit. I think that's the best possible realization of ggplot you can get in Python.

But I think there's things about the design of the R language that make certain tasks much easier and more expressive in R code than you'll ever be able to do in Python. I think that comes down to, at the heart of it, R is more of a special-purpose programming language, designed from the ground up to support statistics and data science. I think that has a lot of benefits, particularly if you've never programmed before. I think you can get up and running using R to do data science. You can do that without learning a ton of programming. You can get up and running pretty quickly.

Then there's things about the language that other languages look at R and they're like, “Oh my God, that's a terrible idea,” or, “That makes me want to throw up in my mouth.” But there's so many things that are so well placed to support interactive data science where you really want that fast and fluid cycle where you're trying things out.

That obviously leads to maybe a little bit of weakness on the, “Now I've got this thing and I want it to do the same thing again and again and again and again.” R tends to be a little bit magical. It tries to guess a little bit more at what you want. That's great when you're working interactively and it guesses correctly. It's not so great when you're working on a server somewhere else and it guesses the wrong thing.

But R, everything about R, I think makes it such a fluid environment for exploring your data, digging into it, figuring out what's going on.

**Jon Krohn:** The hybrid cloud promises freedom, but for AI and analytics, it can feel like juggling chainsaws. Data silos hold you back, tool sets clash, and managing resources across environments becomes a nightmare. This is where HPE Ezmeral Software steps in. On May 2nd, join a free webinar powered by Intel Xeon Scalable processors and HPE Enterprise designed for data science professionals facing these hybrid cloud AI challenges.

You'll learn how to empower AI model building and training with seamless access to global data sets, leverage built-in connectors and a curated open source ecosystem to focus on innovation, and trade in Frankenstein infrastructure for consistent environments that simplify resource management and accelerate any AI journey. See the show notes for the link to this free webinar on May 2nd.

![A smiling portrait appears beside the words “SuperDataScience Podcast w/ Jon Krohn” and an audio waveform.](images/01605.jpg)

Speaking of differences between R and Python, I seem to remember, and you can correct me if I'm wrong about this, but I feel like you have a famous tweet from years ago where you say somebody says something like—and it must have been a famous poster themselves that you responded to, and I can't remember, it might have been Wes McKinney or somebody like that—saying that one of the advantages of Python is that it's faster than R. And then you have this super famous reply of “What is that and I will make it faster.” Do you know what I'm talking about?

**Hadley:** I don't, but I know I've seen things like that in the past.

**Jon Krohn:** It's a misperception because Python isn't actually that fast itself. Whole languages like Julia have come up to be faster than Python.

**Hadley:** I think one of the reasons, often you have the worst arguments with your family and not with strangers. With people who are so similar to you, you tend to have more friction than the people who are really different. I think because R and Python are really close together in the spectrum of programming languages, it's so easy to see all of the little things that look weird to you as opposed to looking at some programming language that's miles away and it looks totally different.

I don't know, I think there's something to that. It's because we're close, you can see these little annoyances. Certainly, when I see things in Python that people are like, “Wow, that's really cool,” I'm like, “Challenge accepted. I will make that better in R.”

## Why RStudio became Posit

**Jon Krohn:** Exactly. Let's dig into that a bit now. For 11 years, you've been the chief scientist at Posit, makers of open source software for data science, scientific research, technical communication communities. Many R users will know Posit as the makers of RStudio, a full-featured integrated development environment, IDE, for R, which I myself have been using for as long as I can remember—as long as I have been typing, I have been using RStudio.

RStudio, as you let slip earlier in this episode when you were talking about plotnine and how you were like, “RStudio is supporting—wait, no, Posit.” Two years ago the company name changed to Posit. I think this is explicitly related to how Posit is now supporting more than just R. Is that right?

**Hadley:** Yeah, the goal of RStudio and now Posit has always been to be a company with a long-term vision. We talk internally about this idea of a 100-year company. When you think about a company like that, obviously no programming language is going to be around in 100 years' time.

![A bearded speaker wearing earbuds sits in front of shelves of books and photographs.](images/01787.jpg)

When we started with R, that's something that's near and dear to many of our hearts and will always be, but we also wanted in the name of our company to embrace that there are now other languages and there will be even more languages in the future. I think about this as the Burlington Coat Factory problem. I don't know if you know Burlington Coat Factory, but they have a lot of ads for them on television, but for a long time they were like, “No, it's like Burlington Coat Factory, it's not just coats.” For us to go into customers and say, “Buy RStudio, it's not just R,” it's hard to make that story.

We wanted to say, hey, for a long time now our products have supported not just R, but Python and Julia and other tools. We don't want to lock ourselves into this “we're going to be R forever,” regardless of what happens with the rest of the world. Renaming to Posit, rebranding to Posit was about saying we're in this for the long haul and we care about data scientists regardless of what tool they're using.

## Piping in R and method chaining in Python

**Jon Krohn:** Nice. One of my favorite things that you can do really well thanks to the dplyr library that you led development of is piping. You can extremely easily have functions passed—if people are familiar with Unix programming, the pipes there, where you have output from one function go to the input of a next function.

Prior to me discovering dplyr, which was probably around 2010, does that make sense? Prior to that, I would have so many variables in my workspace. It was such a pain to keep them all straight and you end up in these weird situations where, should I be investing time thinking about the name of this intermediate variable? Am I going to use this later? Or should I name it, like, intermediate variable 15 and have really ugly code?

Piping gets rid of all that, where you can read the flows like a sentence. You're like, okay, this preprocessing step happens, then this next, and you can see it so easily. It makes it so elegant to read.

Do you think we'll get to a point where—and I have used some kinds of piping attempts in Python, but my experience of that has never been—and I guess it's been a few years since I've tried, but it seems like it's never been as smooth or as easy as with R. Maybe that's related to what you were talking about earlier with data visualization.

**Hadley:** Yeah. The native equivalent of piping in Python is method chaining. If you're using pandas, you do `something.something.something.something`. But the big difference between method chaining and the pipe is in method chaining all of those methods have to come from the same class. They have to live in the same library, the same package. Whereas with piping, they can come from any package.

I think the thing that's really interesting about that is that that has meant Python has tended to have these fewer, bigger packages like pandas and scikit-learn, matplotlib—everything, in order to work with method chaining, has to be glommed into this one giant package. Whereas with R, because you can combine things from different packages, the equivalent of pandas is dplyr and tidyr and readr and a bunch of other things. It's way easier to add additions to ggplot2 than matplotlib that work exactly the same way because you can combine them with different pieces.

I think that's one of these interesting, subtle differences in language design that lead to fairly big impacts on the user experience and almost even how the community has to work together and form.

![The same speaker appears on camera, seated in front of a bookcase.](images/02034.jpg)

## Connecting R and Python with Arrow and DuckDB

**Jon Krohn:** Yeah, it makes perfect sense. Your explanation is so simple for how that's happened, and that had escaped my attention as to why it works so well in R. When you were last on this podcast four years ago, you said that you wanted to marry the Python and R languages. Four years on, how do you assess the progress made in achieving this dream, especially through projects like Apache Arrow?

**Hadley:** Yeah, I think we've come a long way, and Arrow has made a big difference in being able to seamlessly move data from one platform to another, one programming language to another. Coupled with that, I think the other technology that's really interesting is DuckDB. You can use DuckDB from R, you can use it from Python, and you don't have to have a database file. You have a directory full of Parquet files. It means that people are using the same kinds of tools, just expressing them in the language that they feel most comfortable with.

Another similar thing is Keras and a lot of the machine learning toolkits in Python. The reason that they are fast is not because Python is fast, it's because you express those high-level ideas in Python and then they get compiled down to some low-level machine code. That's why packages like the Keras package for R, which is maintained by one of my colleagues at Posit, Tomasz Kalinowski, do the same thing. You express these ideas in R rather than Python, but then it gets compiled down to machine code using exactly the same toolkit.

I think that we're going to continue to see more and more of that. R is not fast, Python is not particularly fast. What is fast is people really care about stuff in Rust and C and then you write a more user-friendly interface on top of that to the programming languages that data scientists use every day.

**Jon Krohn:** Yep, makes perfect sense. Those libraries that you mentioned there are super cool in addition to the Arrow that I mentioned, speaking of Wes McKinney. We have a whole episode about that. Let me quickly look up the number here.

Back in episode number 523, we had Wes McKinney on, and he talks about the Apache Arrow project at length. Really cool one. The other projects you mentioned there, DuckDB as well as Keras for R, super cool, invaluable packages that people should be trying out on the show for sure.

**Hadley:** Arrow's also been top of mind for me lately because I've been working on some enhancements for the bigrquery package, which allows you to get data from BigQuery. Previously, the way that the bigrquery package used to get data was downloading the data as JSON. JSON is a great interchange format, but it is horrendously inefficient if you're sending data frames of data.

Thanks to some folks who have been working on the bigrquerystorage package, which talks to the Google API using Arrow instead of JSON, you can download data an order or sometimes two orders of magnitude faster because you're using a data format specifically designed for the type of data that data scientists care about. It's nice to see that in practice and that dream of Arrow of, you've got data over here and you want to get it over here, let's make that as easy as possible.

![The speaker remains on camera; no data or code is shown.](images/02260.jpg)

**Jon Krohn:** Mm-hmm.

## Multilingual programming and generative AI

**Jon Krohn:** Speaking of multiple languages and interchanging between them, do you personally encourage teams to be multilingual, or do you often write in multiple different languages, maybe even within the same project? How do you think about that in your own?

**Hadley:** I'm 100% R, and as far as I can tell I probably always will be. That's my job. If there's something that I could do better in Python, I will write an R package so that I don't have to. But that's not the reality of most people's lives and most people's jobs.

I think most people tend to be 90% R or 90% Python, but in general, it's better to be pragmatic. If there is something that's way easier to do in another language, you can learn the basics of R, you can learn the basics of Python pretty quickly so you can use that tool.

I think that's one area where generative AI is really interesting, being able to generate code in another language quickly. I've been using it quite a bit to generate JavaScript because I do the occasional web thing. I really like it because I know enough about JavaScript that I can look at what it produces and say, “That looks right,” but for me to manually figure out would take so much longer.

I think it's really interesting to think about how that's going to affect programming languages. If it's really easy to translate between them, maybe this means the barriers between them are going to erode a little bit more.

**Jon Krohn:** I think that's right. It's amazing that we've gotten this far in the episode without talking about generative AI yet. That's nice, refreshing. Looking at all the topics we have lined up, I don't think any of it touched on gen AI, which is kind of crazy today.

But as you were talking earlier about how Posit is aimed to be a 100-year company and we think about what programming languages will there be 100 years from now, that was bouncing around in my head as you were speaking. I was thinking how I wonder if 100 years from now anybody will be programming, because I wonder if natural language expression of things will be so powerful, or I wonder if we'll be working at all. I don't know. It's going to be like a Mad Max hellscape.

I think the other thing that's really interesting to me, though, is if people are really going to be using generative AI LLMs for programming a lot, what does that mean for new programming languages, which are not going to have any training data available for them? That seems like that's going to raise the barrier to new languages even further.

**Hadley:** Yeah, it's also like, what happens to Stack Overflow? Are we sort of like this idea of poisoning the well? People are stopping using Stack Overflow, which is fine in the short term, but where's all the training data going to come from in the future? It's exciting and scary.

**Jon Krohn:** Yeah, it is exciting and scary. I have this perhaps completely unfounded intuition, and there's people way smarter than me who have spent a lot of time thinking about this who could easily crush what I'm about to say. You might even do it right now.

But somehow I have this feeling based on how quickly issues like hallucinations have been stamped out, like the jump between GPT-3.5 and GPT-4 with how much less it's hallucinating. I have this completely unscientific, uneducated intuition that somehow we're going to be fine on this front, that we're not going to end up having a complete—there's a specific term for this, you probably know it. What is this concept of the degradation as we only have synthetic data and then gen AI feeding into itself?

**Hadley:** Yeah, I know that.

**Jon Krohn:** Yeah, there's a specific term and I've used it on this podcast before. If somebody can send me a message on social media and be like, “You bonehead, two weeks ago you talked about this with this guest that's an expert in it.” But that concept, it's something like degeneration, that kind of sound, that kind of vibe.

I don't know, I somehow feel like we're going to figure it out, that even though people will probably contribute to Stack Overflow less and less, that the quality of generation that comes out—and I guess part of maybe what gives me confidence is my recent experience with Claude 3 from Anthropic, which I have found so amazing. I went overnight from using GPT-4 all the time every day to using Claude 3 because everything is so sharp.

The interesting thing about that is they do tons of synthetic data generation as well as reinforcement learning with AI feedback as opposed to human feedback. It seems to me like going in that direction is going to be okay. But anyway, I've gotten really off-piste.

**Hadley:** I think the thing that makes me less optimistic is my Tesla and this promise of self-driving cars, which doesn't seem to be getting any closer. Every, I don't know, 50% of the time that I pull into our garage, it thinks the random collection of tools on the wall is like a semi. And that's clearly something that's been very much hyped.

It's going to be interesting to see: we're clearly in this explosive growth, and is it going to flatten off or is it going to keep going or is it going to get steeper? Who knows.

**Jon Krohn:** It is interesting. Hadley, I don't know if you knew this or not, but that's called full self-driving. It can fully self-drive.

**Hadley:** I don't know if everyone got it, but we got the full self-driving for free for a month, so I've been trying it out. Sometimes it's great, but a lot of the times you're like, “Oh my God, this is scary.” I don't understand how people get into these accidents with the self-driving because I'm like, there's no way I would trust this without keeping my hands white-knuckle on the steering wheel because I don't trust it.

**Jon Krohn:** Since the start of April, I've been offering my Machine Learning Foundations curriculum live online via a series of 14 training sessions within the O'Reilly platform. My curriculum provides all the foundational mathematical knowledge you need to understand contemporary machine learning applications, including deep learning, LLMs, and AI in general.

The linear algebra classes are wrapping up soon, but my calculus, probability, statistics, and computer science classes are still to come. The first two calculus sessions are open for registration now. We've got the links for you in the show notes, and those will cover all the essential calculus you need for machine learning.

Calculus level one will be on May 22nd, calculus level two will be on June 5th, and registration will open soon for calculus levels three and four, which will be on June 26th and July 10th. If you don't already have access to O'Reilly, you can get a free 30-day trial via our special code, which is also in the show notes.

![A SuperDataScience Podcast graphic shows a portrait of Jon Krohn beside his name and an audio waveform.](images/02716.jpg)

I guess back on topic. When we were on Posit and the flow that I'm in, we were talking about multilingual usage.

We don't need to have a long discussion of this, but I suspect, Hadley, that some of our listeners out there are doing their data analysis primarily in Excel. Python was recently integrated into Excel. Do you think that in the future Microsoft might support R too in the Excel environment?

**Hadley:** Probably not. I have a vague sense that someone told me the way that it works, and the way that Python works in Excel is pretty unpleasant and pretty hacky. But I think it's true that probably 90% of data science is still done in Excel. And that's a huge audience of people going from a no-code environment to a code-first environment, I think.

So many people benefit from that, and starting to code for the first time is scary and it can feel intimidating. I think that's another place where large language models are going to come to play and be interesting. But the more we can do to help people switch from that point-and-click environment to something that's more reproducible, something where you've got code that other people can read and critique, that's really valuable.

## S7 and object-oriented programming in R

**Jon Krohn:** Maybe we won't be going down the Excel route, but another big innovation for R that has happened recently is R7, which I heard about for the first time doing the research for this episode, or reading Serge, our researcher's research for the episode. Do you want to tell us about R7 and the problems that it's aimed to address?

**Hadley:** We actually renamed it to S7 relatively recently. It's called S7.

![A bearded guest wearing earbuds sits in front of a bookcase; the SuperDataScience Podcast logo appears at lower right.](images/02841.jpg)

It's called S7 because this is a lot of historical minutiae, but the language that came before R was called S, and S introduced object-oriented programming in S version 3 and S version 4. In R there are two types of object-oriented programming, S3 and S4, two chief types. The idea of S7, aka R7, was to try and take those two things together and get the best of both worlds.

S3 is a very lightweight set of conventions. It's not like object-oriented programming in any other language. It's very, very lightweight. S4 swings too far in the other direction. It's very formal, there's a lot of boilerplate, it's quite complicated, things can go wrong in weird ways.

The idea of S7 was to try and find the sweet spot in between them, take the nice features that S4 had, add them on top of S3 in a backward-compatible way so that we can hopefully switch. Hopefully we're not adding another object-oriented programming style to R, but we're supplanting S3 and S4 over time because everything you can do in those two you can do in S7, and you can do it more easily, and there's better documentation and tooling and that kind of stuff.

**Jon Krohn:** For our listeners who don't have a computer science background, what does it mean for a language to be object-oriented and that it can have these kinds of grades from lightweight, like you described with S3, to—

**Hadley:** I don't know. You have objects and you program with them. I don't know, and it's especially weird in R because when you're using R, you're not aware that you're using object-oriented programming, unlike in Python where I think you're much more aware that you have objects and you call methods on those objects.

Object-oriented programming is much less important in R as a data scientist. I think you benefit from it because packages use it. I think the main benefit to you as a data scientist is not that you're going to be writing S7 code, but the packages that you use are going to, and they're going to be able to write code faster and more correctly from the get-go. Hopefully more of a general uplift of developer productivity in R, probably not going to affect data scientists day-to-day that much.

## Posit's long-term mission and public benefit model

**Jon Krohn:** All right, cool. Speaking of switching between different levels of object-oriented programming, you've already mentioned on the show how Posit has an ambition to build a company with a suite of tools that could last 100 years. What kinds of principles or philosophies do you think are critical to creating a legacy that lasts that long in technology?

**Hadley:** That's a good question, and I don't think we know for sure. But one of the things that make us different as a company is that we are a public benefit corp, a PBC or a B Corp, rather than being an LLC. What that means, fundamentally baked into our charter, is that our sole goal is not to optimize shareholder revenue, which is the classic LLC model. We explicitly consider other stakeholders, like the community and our employees, in what we're trying to do as a company.

I think that is pretty special because we can say legitimately, we don't want to make products that lock you in. We want to help you, and we're going to sell you products that are going to help you do your job, and you're going to hopefully pay us money for those because they save you time, they allow you to do things that you couldn't otherwise do. But we're not just about that money. We care about your life as a data scientist. We want to build tools for you, we want to build open-source tools for people that don't have a bunch of money, we want to improve academia.

I think that's part of the mission, is we're not just optimizing for short-term profit. We can say we're going to take a longer view. Part of that is also we're not a VC-driven company. We don't have to explode in either a good way or a bad way in three years' time where our investors want to get money out. We can say, hey, we've got the time, we've got the long-term financial stability and the vision to look out a little bit longer in the future and do the right thing rather than the expedient thing.

**Jon Krohn:** It is a super cool company. There are so many amazing people who work at Posit. So many of the biggest names in data science work alongside you at Posit. On top of that, I know some of the investors that have invested in Posit, and they're so excited about the mission that you guys have. It's an incredible company.

**Hadley:** Another thing that I think has been neat is there's also a bunch of people at Posit that you don't see from the outside who are fantastic in finance and sales and people ops. We couldn't afford them usually, but they're drawn to this mission. They've done their time in corporate America. They now don't just want to work at a company that cares about itself and is optimizing its bottom line, but they want to work at a company that is trying to do good in the world in some way. That's really cool.

![The guest speaks from the same room, with books, photographs and a plant visible behind him.](images/03204.jpg)

## ggplot2 and the Grammar of Graphics

**Jon Krohn:** No doubt. Switching gears a bit here from Posit in general back to a topic that I assured our listeners we would get back to later on in the episode: you created ggplot2, which is to this day the most popular data visualization library for R. It's had nearly 140 million downloads at the time of recording, which is crazy. You have an associated book, *ggplot2: Elegant Graphics for Data Analysis*, which is super popular.

My understanding from using ggplot2 now for over a decade, if I remember this correctly—you can tell me what I get wrong here or elaborate on it a bit—but it's based on a Grammar of Graphics principle, which I guess was a book, and that didn't necessarily have anything to do with programming. It was a way of expressing visual information. You picked that up and you converted it into a programming framework.

**Hadley:** The *Grammar of Graphics* book by Leland Wilkinson felt like a book written for me because I read it and I was like, wow, this is how I want to be able to think about visualizations and describe visualizations with code. That's what I attempted to do, turn the book into something that you could use for free with open-source software. If you go back and read the book, there's plenty of deviations and places where maybe ggplot2 didn't capture the full spirit of it, but overall I think it's a pretty high-fidelity implementation.

![The guest is shown on camera; no graphics or code accompany the discussion.](images/03287.jpg)

That idea of pulling apart these pieces, not thinking about this list of graphics, like a pie chart, a line chart, a bar chart, but thinking about these components that underlie the graphic, like the data and the scales and the geoms and the stats, is a really powerful way to think about visualizations that allows you to create the thing that's tailored specifically for your problem that maybe no one has ever created before.

## Reproducible communication with Quarto

**Jon Krohn:** Following on from this already very popular ggplot2 package, how do you envision the future of data communication, data publication, particularly with the development of tools like Quarto, which you mentioned earlier but we didn't talk about in detail? Maybe describe the key features of Quarto and how that fits into this whole data visualization perspective.

**Hadley:** Quarto at its heart is a tool for communication, particularly scientific and technical communication, because what it allows you to do is integrate your code and its results with your thoughts about the results. You can write text and integrate it with your results, as opposed to having a Word document where you may be copying and pasting plots in. With Quarto you end up with this document that is 100% reproducible, that as the data changes you click a button, it reruns all the code, recombines everything together, and you have this high-fidelity document.

![The guest remains on camera in front of the bookcase; no Quarto interface is shown.](images/03354.jpg)

There's a bunch of cool things about Quarto. Compared to its predecessor R Markdown, Quarto works really well with Jupyter notebooks as well. If you've got a Jupyter notebook, which is a fantastic tool for you as a data scientist and your colleagues who are data scientists, but if you're sharing that with other people, you might not want to share all the details. Quarto will help you turn that into a polished PowerPoint presentation, a polished PDF, a polished website, a polished book, but something that's aimed at not just showing the mechanics, which of course you can show if you want, but the thinking behind it, the explaining what's going on with the data.

**Jon Krohn:** That's super cool, and I was a big user of R Markdown. I haven't used Quarto yet myself, and it sounds like I need to be, particularly for that element that you described there, of being able to hide things.

I have a number of times in my corporate life or in my commercial life created Jupyter notebooks in situations where, for whatever reason, a Shiny tool wasn't the right thing. There was something about what I needed to be building where it made sense to me to create it in Python in a Jupyter notebook, and then I hand it off to somebody who doesn't program, and they have to see all kinds of things about the notebook that are probably confusing to see. To be able to hide those things with Quarto sounds really cool.

**Hadley:** Because Quarto is built on top of Pandoc, you can produce pretty much any type of output you can imagine, which is really cool. All the books I write today are written with Quarto. I make a free and open-source website that everyone can read for free, and then it also creates a PDF that the publisher gets and turns into a physical book. You can turn it into an EPUB as well. It's nice to have that single source that you can then produce multiple versions of.

## Reaching communities beyond R

**Jon Krohn:** Very cool. Throughout this episode we have been talking about, not just in the context of Quarto but in lots of items over this episode, particularly the name change from RStudio to Posit, communities beyond the R community. With the rebranding to Posit and the expanded mission, how does the company engage with and foster communities beyond the R community that RStudio was already easily the best-known brand within?

**Hadley:** That is a very good question and something I think we're trying to figure out too. We've had it easy for so long because I think it's fair to say that RStudio is beloved in the R community. Everyone knows who we are, and most people like us. Now we're coming into the Python community, which is much bigger, and we're a small fish in a very big pond, and we're trying to figure out what we should be doing.

On top of that, in the last five years or 10 years since we had to promote stuff, new things, it's all changed. We don't use Twitter anymore. It's now like, should we have a TikTok account? How are you going to reach out to a developer community? It's changed quite profoundly from when we were promoting the tidyverse, promoting Shiny, promoting R Markdown.

![The guest appears on camera in front of shelves of books and photographs.](images/03593.jpg)

I think it's something where we're trying to learn, doing the things that make sense everywhere, carefully listening to the community and trying to fix their pain points, and trying to figure out what's new: how do we find the people where they are and reach out to them?

**Jon Krohn:** Nice. Sounds sensible enough. Tricky question. I realize you're not in the marketing department, so.

**Hadley:** I get involved in a bunch of discussions, but it's interesting, and it's much harder, feels much harder to me than it used to be. I don't know whether that's because it is actually harder or I'm out of touch with the youth of today, so I'm not sure what we should be doing.

## Finding statistics with Charlotte Wickham

**Jon Krohn:** It's hard to know. But a funny thought that came to mind for me just now, and I don't know why it took me so long for this to come in, but earlier in the episode one of the first things that we were talking about was you made this comparison of how with R and Python, them being so similar, it's like a family dynamic where because you're so similar you end up having these heated exchanges.

That tipped me off to a thought just now about how you have a sister, Charlotte, who is also a statistician. She's a long-time university statistics professor like you are, and she even works at Posit, right?

**Hadley:** Yep, that's correct.

![The host smiles on camera as the guest confirms that his sister works at Posit.](images/03691.jpg)

**Jon Krohn:** What are your arguments like? Let's hash out your last argument with Charlotte on air. I'll play her.

**Hadley:** I'd say we mostly try not to talk about work stuff that much. It is funny, though, to work with the same company as your sister.

**Jon Krohn:** How did that evolve? I don't know who's the older one, who's the younger one.

**Hadley:** I'm the oldest by three years, but we did a few courses at college together because I originally started off in medical school, so I did a three-year degree, a Bachelor of Human Biology, and then decided I didn't like that, so I went back and did a Bachelor of Science. We ended up overlapping, and I still remember there were some classes after lunch that I would routinely fall asleep in and rely on Charlotte's notes.

But I think we both got to statistics or data science through a process of elimination. I started in medical school, she started in physics, and both eventually ended up in a place where we both did our undergrads at the University of Auckland, the home of R. We were exposed to a bunch of R there, and I think that's what got us both into it.

**Jon Krohn:** Nice. That makes a lot of sense. I don't know, it is interesting. I have a sister who's two years younger as well, and we also converged in roughly the same place from completely different backgrounds, and it's interesting how that can happen.

**Hadley:** I don't know. For me, this kind of work, working in data science, working in AI, I think it's the most exciting thing and that everyone should be doing it, and so why isn't that the career choice that everyone's making?

## Contributing to the tidyverse

**Jon Krohn:** On that note of this being obviously the best job, you had mentioned when you were on this podcast last time that you thought everyone should learn to code. Maybe GenAI has changed that a bit because maybe people don't need to as much. But on the note of coding, do you have advice for people who would like to be contributing to the open source R community, maybe even particularly to the tidyverse?

**Hadley:** After Posit Conf this year in Seattle on August 15th, we're going to be doing a tidyverse developer day. If you can make it to Seattle on that day, that is the best way to learn how to contribute because we're going to have about 60 folks in the room along with 20 helpers. We help people get started with their first pull request on GitHub, learn how to document stuff with roxygen2 and the whole R packages workflow. That's a really fun day.

If you can't make it to that, like most of the people in the world, I think the key is to find somewhere to start small where you're still making a meaningful contribution. I think one way to do that, particularly for anything I contribute to, is that I am terrible at proofreading stuff, so there's almost always small typos and grammatical errors that you can fix in my work.

That helps, I think that does genuinely help people, and it's a great way to get started because you can learn the mechanics of how do I do a pull request, how do I build the documentation for a package, how do I check a package, without having to also master all of the technical skills at the same time. I think documentation's a great place to start.

The other place is to look at issues, see if you can help the other person get a little bit further, or maybe even help them produce a useful reproducible example so that when the developer of the package does come by, they've got something clean and crisp that illustrates the problem. That's a great way, I think, looking at someone else's problem and trying to recreate it yourself is going to be a great way to improve your own programming skills too.

**Jon Krohn:** Nice. This is a complete change of topic, but it's where I've gotten to in our topics to cover. We covered all of the technical stuff that I wanted to, and so I don't have a good transition, audience. My apologies for this next topic. It's a complete, jarring topic change.

![The host, wearing headphones and a SuperDataScience Podcast cap, leans toward the camera.](images/03966.jpg)

But on your website you have listed, and we'll be sure to put these in the show notes, you have Wickham family recipes, and you also have a nicely designed page of cocktails, which could almost be printed as a menu in a restaurant. It's very nicely done.

**Hadley:** I don't have it anywhere here, but I have turned those into a book as well.

**Jon Krohn:** I'm not surprised. It's 161 cocktail recipes curated by yourself. You can browse by ingredients or browse by tags. You can click through and say, wow, I really like banana liqueur, and find all the cocktails with that in it.

That's a fun resource. I'm sure there are some listeners out there that will be checking that out. I got that in the show notes for you, and so that's a fun thing to check out.

**Hadley:** Also, one of the first places where I was blown away, let's bring it back to GenAI again, is that cocktails website is powered by a YAML file that has all the cocktails and their ingredients in. I was really impressed when RStudio enabled Copilot integration: it enabled it for every file, including the YAML files.

Now I can type in title and then the name of the cocktail, and a good 75% of the time it completes the ingredients using exactly the same YAML syntax that I use for every other cocktail. I was like, wow, that's pretty neat. That's pretty cool.

## Making time for deep work

**Jon Krohn:** That is very cool. My question for you is, given that you obviously have interests beyond programming, work, how do you optimize your routine or your flows? We talked about getting into a flow state earlier in this episode, so it sounds like something that's important to you.

![The host appears on camera against a backdrop of a white sofa and plants.](images/04080.jpg)

We also pulled out from a video that you made a long time ago, actually just seven months ago, on the Posit PBC YouTube channel, you gave us a hint that key to your routine is prioritizing creativity and productive work first. I don't know if you want to elaborate on that.

**Hadley:** I think one of the things we've tried to make part of the culture at RStudio and now Posit is this idea of deep work, and that it's okay to carve out three or four hours or more from your schedule to be able to invest in some project that you need to have that level of focus on. I still manage to do that. I try and keep Tuesdays and Thursdays free from meetings so I can focus on programming challenges.

Recently it feels like I've had a lot more meetings and more manager stuff, which I don't love. It's important. It's not something that amps me up, but I know it's important and I do it. That's something I'm really hoping to get back to more in the coming weeks, carving out that time, finding some big technical problems to get my teeth into.

One of the things I have been thinking about quite a lot and trying to learn more about is R in production or data science in production, trying to understand what does that mean really? And then once I've solidly understood that, really thinking systematically, how can we make that easier for folks using R, both with our open source products and with our pro products? I'm excited to start digging into some of those technical challenges.

## Data contracts and teaching data science with AI

**Jon Krohn:** Yeah, certainly. That is another classic quip from Python developers, that you don't use R in production, but of course you can. Lots to dig into there, I'm sure. Beyond that, what else are you excited about in this fast-evolving data science field? Are there particular challenges or paradigms that are up and coming that you're really excited about?

**Hadley:** I don't know if I'd say I'm excited about it, but interested in it, is these ideas around data contracts. Now many data scientists are working hand-in-hand with data engineers, who are giving them—that's where they get their data from. But often that data is not produced primarily for data scientists. It's produced for some other business purpose.

![A bearded speaker sits in a home office in front of shelves of books and photographs, with the SuperDataScience Podcast logo in the corner.](images/04254.jpg)

And then the data engineers change that data in order to optimize that other business purpose, and then all of the data scientists' dashboards and models break with confusing and bewildering error messages. That seems like an interesting intersection of technical and people problems. It definitely seems to be something a lot of companies are struggling with right now.

I don't think I want to solve that, but I want someone to solve it so I can be like, okay, this is a good framework for thinking about it, and then maybe I'll copy some of the tooling in R to make that a bit easier. I think that's interesting.

Generally, I'm not super invested in it, but curious about LLMs and generative AI, and particularly how is that going to affect learning R for the first time, learning data science, and teaching it too? Because it fundamentally changes what questions you can put on an assignment and what questions a student can answer without having to put in any intellectual work of their own. I'm very much always in favor of leaning into that. If now there's a question that a computer can answer, we need to find new questions.

But I think that's interesting, and I don't think I'm going to be fitting my own models or training models or understanding the math behind them, but purely, how does this change the way we think about teaching data science? It's interesting, and how can we build this into our tools, what are the resources we should be thinking about, all that kind of stuff.

**Jon Krohn:** Interesting, exciting, and scary. I met a professor at the University of Illinois a couple of nights ago at the time of recording at Data Universe. It's a new conference that was held for the first time in New York this week at the time of recording, and I met this University of Illinois professor at a dinner. He was sitting next to me, and he was doing some really cool things with GenAI in education.

He had created a whole bunch of documents. He was describing how there's this problem increasingly with getting corporations to share real data for students to work with. He created a fake company called Nile, which was supposed to be like Amazon, and generated dozens of business documents and data tables, and then had all of that built into a chat interface so that students could use that as a key stakeholder that they're working with in the business and create data products for. I thought that was cool.

**Hadley:** Yeah, so many possibilities, and it's going to take a while to figure out how to use them effectively.

**Jon Krohn:** For sure. That's the end of my questions. Hadley, we've got a crazy number. I'm going to have to curate them. My apologies to listeners who asked so many questions.

We had a pretty sure record number of questions for Hadley, which is cool. It shows how much of an impact you have in the community in general, Hadley. Lots of big-name guests, but I've never seen anything like this. I'm going to pick a few.

First of all, Austin Oglivy, thank you for connecting me with Hadley. He said that he's looking forward to this episode in one of his comments on LinkedIn. I should have mentioned it at the outset that it was thanks to Austin for connecting us that you are here. Really appreciate that. Me sheepishly making eye contact 10 years ago and not being willing to talk to you at the Joint Statistical Meetings didn't cut the mustard.

## Q&A

**Jon Krohn:** Here's one from Matthias Baudino. Matthias is a long-time listener. He's a BI analyst at a company called Brain Technology, and this question ties into a lot of the R and Python stuff we've been talking about here. He's wondering if there is a combination—and I don't know if this is something you think about—is there a combination of Python libraries out there that could give you equivalent functionality to the tidyverse, or is there nothing out there like that?

**Hadley:** I will tell you that if such a thing existed, I would call it the Pyverse. But that is as far as I've got. I think there are two packages that are close to the major pieces of the tidyverse, and that's plotnine for ggplot2 and siuba, which is very similar to dplyr.

**Jon Krohn:** Siuba.

**Hadley:** S-I-U-B-A. Plotnine is developed by Hassan, who I mentioned earlier, and siuba is developed by Michael Chow, who's also at Posit now. I don't have any plans to try and make the Pyverse for Python. I think Python's a different environment. It's much more diverse than R. It's not clear to me that having this kind of centralized, cohesive set of packages would work.

But me and my team remain 100% focused on R, so I'm always happy to talk to people working on stuff in this area in Python and give my two cents, but not something that I'll be working on personally.

**Jon Krohn:** Nice. We had Doug McClain, who's a lead data scientist at Tesco Bank, also a long-time listener who's asked many questions of guests in the past. Thank you for all those, Doug. He wanted to make sure that we talked about Shiny and deploying apps in R as well as in Python, and he wanted to make sure that we talked about how much better R Markdown, or now Quarto, is relative to Jupyter notebooks. He wrote “yuck” next to Jupyter notebooks.

**Hadley:** Jupyter notebooks are great as a tool for analysis. They're not great as a tool to share with decision makers in your organization, and Quarto now fills that gap. You can have that Jupyter notebook and then relatively easily turn it into a polished PDF or Word document or HTML file. It's really worth looking into if you use Jupyter.

**Jon Krohn:** Moving along from my LinkedIn post that you were coming up to my Twitter post, someone named Econ Fella wrote, “Just tell Hadley that we miss him on Twitter. This place sucks now.” Interestingly, originally Twitter had hidden that. It said, “This post may contain offensive language. Are you sure you want to view it?” It's funny, somebody's written some code somewhere where someone says “Twitter sucks.”

**Hadley:** Yeah, I did.

**Jon Krohn:** Twitter misses you, but I totally understand why you would move on.

I don't even call it by what it's called these days.

**Hadley:** Yeah, I know. I'm still angry and annoyed by that whole thing, and there's no obvious successor in sight. I'm on Mastodon, which, I don't know, it's only going to appeal to the most technical of technical people. I found it hard enough to get up and going on it.

I'm on LinkedIn, which I still cringe when I use LinkedIn, but it's fine. And then, I don't know, Threads feels like switching one billionaire to another billionaire. I've heard good things about Bluesky, and I know people have been encouraging me to check it out, so maybe that will be something I try, but it's another social media platform.

**Jon Krohn:** That seems to be the way to probably go as a replacement for Twitter. It seems to have some momentum. But we will have your Mastodon account linked to in the show notes for people who get that up and running to join you in there.

**Hadley:** People who figure it out, you're very welcome to message me on there.

**Jon Krohn:** Back to a couple other questions that we haven't already covered in the show. This is an interesting technical one from Lelouche. Does Posit still have plans of developing an online collaborative editing platform for Quarto similar to the role that Overleaf has in the LaTeX ecosystem?

**Hadley:** Yes, I'd say we definitely have plans. This is part of the vision: we want data scientists to be able to use Quarto to communicate with decision makers, non-technical folks, so they can comment, they can change the writing. I think that's still some distance away on our plan, but absolutely, we want to make Quarto facilitate the communication between technical and non-technical folks as well.

**Jon Krohn:** Nice. A bit of a quibble here: somebody here says that ggplot2, that name, is at odds with other names in the tidyverse. Do you think you'll ever rename or rebrand ggplot2?

**Hadley:** No, it's a weird name, but it's too late to change it now. I like it. It makes perfect sense to me: Grammar of Graphics Plot 2.

**Jon Krohn:** Bruno Rodriguez wants to know what your top three movies of all time are.

**Hadley:** Oh God, I hate listing favorite things. I don't know what movies.

**Jon Krohn:** Just give us one.

**Hadley:** I really enjoyed the Barbie movie.

**Jon Krohn:** The Barbie movie.

**Hadley:** Yeah.

**Jon Krohn:** There you go. For some reason I was thinking about it today, as I was falling off into a nap, I was thinking about the Barbie film, and I was thinking it is odd that I haven't seen that. It must be a really good movie.

**Hadley:** It is very good. It's pretty fun. I'd recommend it.

**Jon Krohn:** We've talked about Wes McKinney on this show already, Hadley. What can we expect from you two teaming up now that Wes is at Posit? Can you give us any hint into what you might be working on, maybe Apache Arrow functionality with R or the tidyverse?

**Hadley:** I wondered if this question was going to come up, and I can't give you any hints, but I can tell you it's pretty cool.

**Jon Krohn:** Nice. That's as exciting as it gets. That's awesome. Thank you so much for answering my questions and all the audience questions as well, Hadley.

Quickly before I let you go, I know now that you hate listing favorite things, and you don't need to frame this as a favorite, but we always ask guests for a book recommendation. It doesn't need to be your favorite book, just any book recommendation that isn't your own.

**Hadley:** I was trying to think. The book that comes to mind the most, which I love, is *Gideon the Ninth*, which I would describe as lesbian space necromancers.

**Jon Krohn:** Okay.

**Hadley:** It's a really good book. I like it, and it's written by a New Zealand author.

**Jon Krohn:** Nice. That sounds fun. Is that one fiction or nonfiction?

**Hadley:** It's fiction.

**Jon Krohn:** Awesome. In order to follow you after this episode, you already gave us some of the ways to do that, so I'll have the Mastodon link in the show notes. I'll have your LinkedIn profile in the show notes. Any other ways that people should be following you?

**Hadley:** Keeping up with the tidyverse blog. That's where we post everything about new releases, upcoming stuff.

**Jon Krohn:** Awesome. Hadley, thank you so much for taking the time. It has been such an honor to get so much of your time, to be able to speak to a personal idol of mine in this space. What you've done for the community is unreal, and you continue to do.

You have made an unbelievable difference to so many people, letting us get into the flow of programming, dig out some really cool insights, and make a really big impact with data. Thank you so much, Hadley.

**Hadley:** Thanks, John. I really appreciate it.

**Jon Krohn:** So cool to be able to chat with a personal idol of mine. Hope you enjoyed my conversation with Hadley Wickham too.

In today's episode, Hadley filled us in on how the goal of the tidyverse developers is to allow data scientists to spend as much time as possible in a flow state. He also let us know how two of his favorite R packages are dbplyr for converting R to SQL and testthat for unit testing.

He also talked about how plotnine allows for ggplot2-style data visualizations in Python, and siuba allows for dplyr-like data analysis in Python, while Arrow, DuckDB, and Keras for R allow R and Python to be more closely married than ever. He also talked about how Quarto allows natural language and code to be easily blended together into beautiful documents.

As always, you can get all the show notes, including the transcript for this episode, the video recording, and any materials mentioned on the show, the URLs for Hadley's social media profiles as well as my own, at superdatascience.com/779.

**Jon Krohn:** If you live in the New York area and would like to engage with me in person as opposed to just on social media, on May 17th I'll be hosting a panel live at the New York R Conference that will feature iconic open source community members Drew Conway, JD Long, Sumia Kalra, and Jared Lander. There's always pizza and beers afterward, so we can catch up over a cold one then.

Hadley Wickham and other huge names like Andrew Gelman, Hilary Mason, Wes McKinney, and Sean Taylor will be there too. It's so crazy. The New York R Conference is one not to miss, regardless of what programming language you do data science in.

Thanks to my colleagues at Nebula for supporting me while I create content like this Super Data Science episode for you, and thanks of course to Ivana, Mario, Natalie, Serge, Sylvia, Zahar, and Kirill on the Super Data Science team for producing another magnificent episode for us today.

For enabling that super team to create this free podcast for you, we are deeply grateful to our sponsors. You can support the show by checking out our sponsors' links, which are in the show notes. If you yourself are interested in sponsoring an episode, you can get the details on how by making your way to johnkrohn.com/podcast.

Otherwise, share this episode if you loved it with someone who might like it, review the episode online—that I guess somehow helps us build traction on the show—subscribe if you're not a subscriber already, but most importantly, keep on tuning in. I'm so grateful to have you listening, and I hope I can continue to make episodes you love for years and years to come.

![A smiling portrait of Jon Krohn appears beside the SuperDataScience Podcast title and his name.](images/05146.jpg)

Until next time, keep on rocking it out there, and I'm looking forward to enjoying another round of the Super Data Science podcast with you very soon.
