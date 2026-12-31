# Episode 337: Integration and Future of R and Python

## How ggplot2 grew out of a PhD

**Kirill:** Gotcha. I was listening to a podcast with you recently, and it was interesting to find out that ggplot2 came out of—not the main reason for your PhD. It was like a side effect of your PhD, and then you switched your PhD to work on that. Is that the correct story?

**Hadley:** I wouldn't say switched so much as it was something I discovered in the course of my PhD. I did a consulting assistantship, which meant that I would help PhD students from other departments do their statistics.

In the course of that, it brought home to me that often the modeling part of the problem felt like this easy bit you did at the end after you'd done all this data munging and done a bunch of visualizations to figure out what's going on, then you could do the model. But it felt like that modeling wasn't the hard part, which is really weird to me because that's what I'd always been taught in all my classes, that modeling was hard.

**Kirill:** I think that's the case with most data scientists listening to this, that we spend 70 to 80%, at least from my experience and from some of our students' experiences, that we spend 70 to 80% of our time preparing the data. Why do you think that is the case?

**Hadley:** I don't know. I think part of it is that most data is not collected for the purpose of analysis. A lot of the time you are analyzing data that's been collected for some other purpose, for some other set of constraints.

It wasn't collected to make your life easy. It's collected for some other purpose, and now you're trying to get some other value out of it. And I think that means part of the process is getting to grips with how the data is and figuring out how to get it into the form that would be most useful for you.

## From ggplot2 to tidy data and tidyr

**Kirill:** Mm-hmm. You have at least two creations there in that space. You have ggplot2 and the whole tidyverse and also dplyr. In what sequence did you come up with these? Because they all kind of address the same issue.

ggplot2 allows you to visually see the data and helps you explore and see any outliers or patterns in advance. dplyr allows you to work with the data better and link it up with structured data sources. And then finally the tidyverse is a whole collection of things. In which order did they come about?

**Hadley:** Kind of like a little backwards. I think ggplot2 was my first major package. I'd used the visualization tools in R before, which were pretty good, but there were a few things that I found really hard to do. Then I worked on ggplot2, and it made those hard things much less difficult, and then a new set of things bubbled up to being more challenging.

I think one of those things that was particularly challenging was getting the data in the right format, like this idea of tidy data, which I can now explain really easily. You want the columns in your dataset to be variables.

I think that that's really natural to you if you're a statistician or a data scientist, but it's not something that people are born knowing. A lot of data you'll get is in some other format. You'll look at it and you'll be blown away by how crazy that format is, but it makes sense to the person who collected it, and you've got to get it into that form. Then I spent this time working on reshape, and then reshape2, and then tidyr, that helps with that.

**Kirill:** But can you use an example? What data where columns are variables? How can that not be the case?

**Hadley:** One dataset I still vividly remember from my time at Iowa State, the columns were days. Each column was like one day when the PhD student had gone out into the field and recorded something. Then the column headers are like January 1st, February 1st, March 1st. That's a fine way to record the data, but it's really difficult to analyze it that way because you want one column that's like date, and you want another column that's the thing you measure.

**Kirill:** Yeah, gotcha. It's like an unpivoted view would be human-friendly but not machine-friendly.

**Hadley:** Yeah, exactly. Or like recording-friendly but not analysis-friendly.

**Kirill:** Oh, yeah, gotcha. I can see how that would be useful, extremely useful in the case of research because, as you pointed out, it's easy to record that way. It's much harder to record the—

**Hadley:** Yeah. I recently gave a talk about this in Australia, and I remembered this and went back and looked at the code, and I was like, I don't know, maybe I wrote 50 or 60 lines of R code, like a bunch of functions, a bunch of for loops. It was a real programming challenge to get the data in the right format. Then I rewrote it using some of the tools I've been working on lately out of the tidyr package, and it's like six lines of R code now. I think it's not just the number of lines of code, but it's that kind of mindset. It's not like a programming problem anymore. It's now like a data science problem when you're thinking about how do I pivot this data into the form that I want.

## Rethinking SQL for data science with dplyr

**Kirill:** Interesting. On one of your talks you also mentioned that SQL hasn't been changed in like 30 years, and even though it's very broad and powerful, the amount of data we have now and the veracity of data should inspire different ways of thinking about it. Is that something behind your dplyr package?

**Hadley:** Yeah, absolutely. SQL is an amazing language, and the fact that it's, I guess it must be coming up on like, what, 40-plus years old, and it's still being used by hundreds of thousands of people, it's incredible.

I still feel like, I don't know, I still feel like it's very arrogant of me to claim that dplyr might be better than SQL in some ways, but I think it is because it's trying to solve a much smaller problem than SQL is trying to solve. With SQL, the goal is to be able to handle very high throughput of data, capture it reliably, and handle all sorts of problems, whereas I think the problems of data science, at least the problems that I think about the most, are a little bit simpler.

You've got maybe one to five different tables of data. You've got maybe 20 variables. You might have hundreds of thousands or millions of observations. Your data is very long, but it's typically quite narrow, and it's not changing that often. Maybe it's changing every hour, every day, but it's not changing every millisecond.

I think whenever these fundamentals change, I think you can rethink the language and the interface. Of course we've learned a bunch about programming and programming languages in the 40 years since SQL has been around. I think there's some nice things about dplyr that make life a little bit more pleasant.

## Defining data science as data analysis by programming

**Kirill:** Gotcha. Speaking of data science, how would you define data science? Curious to get your thoughts on that.

**Hadley:** My definition is like data science is data analysis by programming, which of course begs the question of what data analysis is. I think of data analysis as any activity where the input is data and the output is understanding or knowledge or insights. I think of that pretty broadly, and then to do data science, you're not doing it by pointing and clicking. You're doing it by writing some code in a programming language.

**Kirill:** Interesting. I guess our definitions would differ on that a little bit because for me data science is like, for instance, somebody who can't program and is really good at communicating insights to business decision makers or government decision makers, I would call that person also a data scientist. But in your definition, I would be more of an analyst.

**Hadley:** Yeah, I think being an analyst is not a bad thing. It's just different, using a different set of tools, and that's a really important set of tools, and the ability to communicate what you've discovered is incredibly valuable. I wouldn't call that person a data scientist in my personal definition, for whatever that means.

## Comparing R, Python and Julia

**Kirill:** Gotcha. Very cool. Speaking of dplyr, I wanted to ask you, I'm guessing the alternative in Python would be pandas. Any comments on how the two compare?

**Hadley:** Yeah, it's interesting. I think one of the things that's interesting about Python versus R as a language is that because of the design of the language of Python, there are these subtle pressures to have larger, more monolithic packages. In some ways, pandas in Python is equivalent to dplyr and tidyr and readr and a handful of other packages in R. It's a much bigger tool.

You can see the same thing with scikit-learn. You've got scikit-learn, which is equivalent to maybe 10 or 20 different modeling packages in R. I think this is interesting because it's both a strength and a weakness. It's great to have these single artifacts that have a unified vision. They can be much more consistent internally, but it's harder to grow them over time. It's harder for people to contribute just pieces of functionality or experiment.

I don't know. That's one of the things I find really interesting about the differences between Python and R. The other thing I think is really interesting is the Julia community. Julia as a language in many ways is more similar to R than to Python.

There's a really nice talk, I forget the name of it, at JuliaCon about this idea that when you're used to languages like Python, there's a surprisingly high amount of code reuse in Julia because of the way the object-oriented programming is designed, which makes it much easier to reuse code across package boundaries, which I think is really interesting.

**Kirill:** That's in Julia?

**Hadley:** Yep. And then R is the same. The basic difference is in most object-oriented languages like Python, methods belong to classes or to objects. But in R and Julia, methods belong to functions called generic functions.

That seems like such a subtle distinction, but somehow that makes it much easier to share code across packages because one package can provide the definition, the interface of a function, and many different packages can provide implementations for different types of object. That seems to be a really good fit for data science somehow.

**Kirill:** Interesting, but in Python couldn't you just take an object and have a dummy object with just the function inside and use that to define it the same way as you do in R?

**Hadley:** Yeah, you can work around it. It's not like this is something that's impossible to do. It's just what's easier and what's harder in the language.

It's a little bit higher friction, and you've got to use this sort of inversion of control type techniques to compose it that way.

**Kirill:** Interesting. Wow, I didn't know that. That's a very cool core difference that then goes into various things. I'm curious, how often do you use Python yourself? Everybody knows you're one of the most famous R users on the planet, but how often do you open Python?

**Hadley:** Basically never. I never write code in Python. I try and read a moderate amount. I'm always looking to see what's happening in the Python ecosystem, how people like expressing themselves, just to see what's going on, what ideas can we take and what ideas can I steal.

But I read Python. I like to keep an eye on Python and Julia and what's going on in Rust. Not like I'm following every detail, but just keeping an eye on what are the hot new exciting programming languages people are excited about at the moment.

## Connecting R and Python through Apache Arrow

**Kirill:** It's interesting that I also heard you say one of your, I guess, dreams or wishes for the next five years is to find better integrations between R and Python. Could you talk a bit about that? What's the purpose of bringing these two languages closer together?

**Hadley:** Yeah, I think one of the things that's interesting to me about R and Python is that the way you write really fast Python code is basically the same way you write really fast R code, i.e. you just write C code. That's a little bit of a simplification, but I think a lot of the high-performance computing in both R and Python is implemented in C, and both R and Python have really good tools to talk with C.

If that's the case, why not team up? Sure, R programmers and Python programmers see the way that programs interact and compose a little bit differently, but if the underlying engine is the same, it just seems to make sense to share that effort.

That's one of the ideas behind the Arrow project, which Wes McKinney's working on. Let's team up. Let's put a bunch of thought into the underlying design of the memory, the data structures in memory, the C and C++ code, and then let's provide interfaces for R and Python so you use whatever makes you most effective as a data scientist.

**Kirill:** Mm-hmm. That's the one somebody mentioned. I posted on LinkedIn that we're going to have this interview, and quite a few students, like over a dozen students, posted questions for you. One of them was about that, that you're working with Ursa Labs on this Apache Arrow project. How's that going so far?

**Hadley:** So far I have not been doing much work on it, but that's one of the things I have planned for this January, is to start working with the Ursa Labs team on an Arrow backend for dplyr. Because one of the things that I think is particularly neat about dplyr is it separates out the interface of the way you describe the operations that you want to do to the dataset from the actual implementation.

dplyr has this native R backend that works on data frames. It's got a backend that translates dplyr code to use data.table, which is another really fantastic data manipulation package in R. It also can convert your R code into SQL code so you can work with a database.

But the next step is to do the same thing for Arrow so you can write dplyr code, the same dplyr code you're used to. It gets translated into calls to Arrow, and then that works on this shared memory data structure where you could be working simultaneously, potentially and eventually, on the same dataset in R and in Python at the same time.

**Kirill:** Mm, but wouldn't the whole notion that in R you have vectorized, like the whole vectorized structure of R, wouldn't that get in the way of ultimately integrating the two languages?

**Hadley:** I think for most data scientists, most of the tasks that data scientists do, that kind of vectorization helps you because you end up writing higher-level statements of intent. That's generally easier to optimize or translate into some other language.

When you're working with low-level for loops, for loops are a very general tool, so you've got to apply a lot more thinking and smarts to be able to translate for loops into something that is really efficient in another language. Whereas when you're working with these vectorized operations like sums and ranks, there's maybe, I don't know, 30 or 40 of these vectorized operations that allow you to solve, I don't know, 90%, 95% of the challenges you face as a data scientist.

I think this works really well for data science. It doesn't, I think, work well as a general programming tool, but for data science somehow I think this idea of vectorized functions matches the problem well enough that it works out pretty well.

**Kirill:** Mm-hmm. I agree with you. I think that in many cases the vectorization of R can be beneficial, more beneficial to data science specifically. However, I'm curious: how do you reconcile that with Python that doesn't have that vectorization? Is it a major roadblock in this project that you're undertaking?

**Hadley:** I don't think so. It's because it's easier to translate vectorized to non-vectorized code because all we have to do is add a `for` loop. But going in the opposite direction is much, much harder.

If I wanted to translate Python code into the R equivalent, I think that would be really challenging because `for` loops are so general, it would be very challenging to translate them back into the equivalent efficient R code. But going from R to Python is much simpler because you tend to have higher-level expressions in R.

## The COPSS prize and putting R into production

**Kirill:** Mm-hmm, gotcha. In one interview you said that you see a company in the following way: that the data science team uses R and the data engineering team uses Python. Oh, by the way, I mentioned this before the podcast, but I want to say it again for everyone who's not aware: congratulations on the COPSS prize. That's a huge, huge accomplishment. How did you feel about that?

**Hadley:** That was fantastic. Obviously it was a great recognition of my work, but I think the thing that was particularly exciting was I'm the first non-theoretical statistician to win it. If you look at the previous winners, they've all contributed to statistics by proving theorems.

It's very clear that that is not what I do. I think it was a really neat signal from the statistics community that programming in data science is important, is really a core part of statistics too.

**Kirill:** Yeah, and I've heard it's like an equivalent of the Nobel Prize for statistics, so huge accomplishment. What I was going to say is that's what I've heard you say before, that it's an interesting shift that the COPSS prize was given not for theoretical development in statistics, but rather it was software and product development in programming.

The question I had was, you see R being used by the data science team, Python more by the data engineering team. How can we use R for developing software, developing products, or is it purely going to stay as an analytical tool?

**Hadley:** I think you definitely can use R to develop products, and people do. I think you mostly see this split not due so much to the fundamental differences between R and Python as programming languages, but more in terms of the background of people involved and where the communities have spent their effort over the last 20-something years.

People with existing expertise in DevOps coming now to apply their skills to data science, they already know Python and they want to keep using it. I think a lot of it is as simple as that.

Part of the reason that Python feels really natural in production is that so many people have already put it in production. There's a lot of existing knowledge in the community. Like, “No one ever got fired for using Python” kind of thinking. I'm sure people have, but it seems like a safe language now.

Whereas R, lots of companies are using in production now, but still the understanding and the knowledge has not percolated out into the community so much. That's something we really think a lot about at RStudio: how can we help people to put their R code into production more robustly?

**Kirill:** What's the plan? How do you think you'll tackle that?

**Hadley:** There's a few different teams working on this. One way we tackle this is RStudio makes money by selling software, and one of the tools we sell is called RStudio Connect. It makes it really easy to deploy R code so it runs robustly in the same environment, day after day after day.

One of the ways my team is working on that problem is, I think there's a switch in mindset from going from analysis and exploration to production, that you have to stop thinking about this very general “What the heck is going on with this data and how do I uncover the important signal as quickly as possible?” to thinking about “How do I write code that is going to work day in, day out for the next couple of years?” And I think there's some sort of mind shift there.

There's definitely different features of the language that naturally help you think in one of those mindsets, but also, whatever language you're in, I think acknowledging that there's different techniques, different approaches that you want to tackle.

One of the things that my team thinks about is, how do we help R users who typically don't have a software engineering background? How do we give them the key skills of software engineering? How do we help them learn about whether it's peer programming or source code control or test-driven development? How do we give them the key tools of a software developer?

They're never going to become the best software engineer in the world, but how can we give them the key tools to start thinking about writing robust, production-ready code?

**Kirill:** Would you say that's an important skill to have for a data scientist?

**Hadley:** I think so. I think you're always better off getting really good at one thing and then expanding your skill set to become better and better at other things, rather than being mediocre at a bunch of things. I don't think you need to feel bad if you don't have a bunch of software engineering skills, but I think that is something that over time, if you develop those skills, increases your impact as a data scientist.

**Kirill:** Yeah, gotcha.

**Hadley:** Improving your communication skills does as well.

**Kirill:** Yeah, it's like we live in a world where analysis allows you to extract insane insights, but at the same time I would say software development is a skill that allows you to build leverage so that you can impact not just one company or one organization or a small group of people, but you can scale your impact to hundreds of thousands and millions of people. If you know how to write good software that is going to be used worldwide or is going to keep working in the background and can scale, that's how you scale your impact.

**Hadley:** Yeah, absolutely. I think that's something I tell people in academia as well. If you really want to have an impact on the world, I think writing high-quality software that people use is just as impactful, if not more impactful, than writing papers that get a ton of citations.

**Kirill:** Yeah, totally agree. As I mentioned before, I posted a question on LinkedIn for people to ask you questions, and we've got quite a few come in. Would you like to go through them and do a rapid fire?

**Hadley:** Sure.

## Choosing R and coding over drag-and-drop tools

**Kirill:** All right. Jennifer Cooper asks, if faced with a choice, why should someone choose R over Python?

**Hadley:** I think R, it's an obvious choice. If you've never programmed before, I think you can learn data science in R and then you could learn how to program in R. I think the other reason to choose R: fantastic community online, a bunch of people really excited that you're learning R and happy to help you out.

**Kirill:** Fantastic, great answer. Another one from Jennifer Cooper: what does the future look like for coding languages like R given the rise of automated ML and drag-and-drop tools?

**Hadley:** I think they're going to remain strong. I am pretty skeptical about drag-and-drop tools because the hard part about programming is not typing. The hard part is not that you're typing words rather than dragging things and connecting with lines. It's figuring out what those connections should be, and programming languages give you this fantastic set of tools for sharing and critiquing that you cannot get with drag-and-drop tools.

**Kirill:** But wouldn't you say drag-and-drop is a faster way to get insights?

**Hadley:** The other problem with drag-and-drop tools is you're fundamentally constrained by the author of that tool. You can only do the things that they want to be easy. Whereas with a programming language, some things are easier, some things are harder, but you're never fundamentally stopped from doing something.

I think in any GUI tool, you always get to a point where you're like, “Oh, I really would like to be able to do this thing that really makes sense for my analysis,” and there's not that widget, so you're stuck.

**Kirill:** That's true, or getting to that widget—I'm learning right now a very advanced level of Tableau, and getting to that widget, you can get there, but you have to know extremely advanced features and concepts. Whereas in programming, as long as you know how to program it, you know you're going to get there eventually somehow.

**Hadley:** The other great thing about programming is, once you've solved it for today's dataset, you can apply it to tomorrow's dataset just as easily.

**Kirill:** Yeah, and then you can turn it into a package and then release ggplot2.

**Hadley:** Exactly. Something like that.

## Learning R without remembering everything

**Kirill:** A third one from Jennifer Cooper: what is your advice to someone learning R who may be overwhelmed by all the syntax, libraries, and modeling techniques? Any tips, tricks, shortcuts to remembering it all?

**Hadley:** I think some of it you have to accept: you're not going to remember it all, and that's fine. It's just like learning a new human language. It takes a while before you can become fluent, and there's no way around that. It happens to everyone, so don't feel despondent.

Don't blame yourself that you're too dumb to remember this. Absolutely everyone has to go through that. I think doing some structured practice can help, like doing flashcard stuff where you practice that one aspect of recall can be valuable.

I think the other thing that can be valuable is find some people to walk down the road with you, so you've got friends, you've got colleagues who are struggling the same as you, who can commiserate with you when things are going badly and can celebrate with you when things are going great.

## Visualizing data before modeling

**Kirill:** Yeah, I agree. It's a long journey, but it's worth getting there. A question from Morgan Mendez, an advanced data scientist who's been on the podcast recently: what is your preferred method of multidimensional analysis?

**Hadley:** I don't know if I have a preferred method of multidimensional analysis. This is a little bit of a glib answer, but I would always start with visualization, to get a sense of what is going on with this data, because I don't know.

I think if the first five discoveries of your data analysis project are not data quality problems, that means there's data quality problems you have not discovered. So, really figuring out what the heck is going on with the data first before you do any kind of formal modeling.

**Kirill:** Gotcha. You wouldn't jump into dimensionality reduction before discovering your dataset?

**Hadley:** Yeah, absolutely not.

**Kirill:** What if you have so many dimensions that it's really hard to even guess where to start visualizing?

**Hadley:** Yeah, that's a problem that I do not have, so I do not have any good advice. I think in that case dimensionality reduction can be really useful. You have to be a little skeptical, take it iteratively, do some reductions, look for the weird points, trace them back to their original variables. Do those variables make sense? Are they looking really weird because NAs have been stored as `-999`? That's the sort of stuff you need to be thinking about very early on.

**Kirill:** Mm-hmm, gotcha. Why did you say you don't usually have that problem?

**Hadley:** Just because of the type of problems I normally work with. I'm not a data scientist anymore, really. I'm someone who develops tools for data science, so I'm mostly playing around with datasets that are interesting to me, which tend to have maybe 10 or 20 or 100 variables, but not thousands or tens of thousands.

## Finding fresh perspectives on familiar problems

**Kirill:** Mm, interesting. I was going to ask you that. This is a question that came to my mind. I was listening to a podcast with you, then reading an interview with you, and I thought, you're constantly coming up with these new things.

Now you're working on dtplyr, so not just dplyr but dtplyr, which sounds like a super exciting project. You have to have a different kind of mindset. I don't know. I could maybe randomly come up with one of these ideas, but unless I look at R from a completely different perspective to what normally people see in it, I wouldn't be able to keep coming up and improving these ideas. No wonder you got this prize, no wonder you're so recognized. Is there a secret? How do you do this?

**Hadley:** I don't know. I think part of it is my long-term memory for things that I've done is quite surprisingly terrible. That means that I can attack the same problem with a fresh kind of view because I've forgotten what the heck I did last time. Sometimes it's kind of embarrassing, like I ask the same question again and again and again, with a two-year—

**Kirill:** Yeah.

**Hadley:** —interval between it. But I think somehow it's part of that. I think one of the challenges is, how do you avoid becoming trapped by your success? How do you make sure the things that you've done in the past that have made you successful—you can't just keep doing them again and again and again and hope to continue to be successful.

It's like this model retraining thing. You can't just fit a model and then expect that model to keep on working year after year after year. Somehow you've got to think, what has changed in the world since I last tackled this problem? How can I come at it with a fresh mindset and maybe tackle it in a new way? That's all very vague. I don't know if I have any—

**Kirill:** No, that's really good. I love that answer. Now I have something to tell my girlfriend next time she says, “You keep forgetting everything.” I'll say, “Well, I'm just following Hadley's advice.”

**Hadley:** Oh, that's awesome.

**Kirill:** But I get your point. Would you say that is a useful skill, to look at things from a fresh perspective, even though it's going to put you behind in terms of how quickly you can address a problem? But do you think that would be useful for data scientists as well?

**Hadley:** Yeah, absolutely. That's this balance: you don't want to be doing this all of the time. There's always this balance, I think, of being successful in the short term and being successful in the long term.

If you just optimize for being successful in the long term, like doing the thing that your boss wants you to do by tomorrow, in the long run you're not successful. But if all you do is think, well, where do I want to be in five years' time? I want to focus on that. I just want to be learning the stuff that's not going to pay off for two or three years. If you do that, you fail in the short term because you've lost your job, because you've missed all these important deadlines.

Getting that balance right, but I think it's really important to carve out time where you're not just solving today's problem. You're thinking about trying to take a step back and saying, well, how could I be doing everything that I'm doing more efficiently?

**Kirill:** Mm, interesting. You speak of balance. Would you say you struck that balance, or would you say you went in the extreme to the other side of the spectrum where you're just thinking about long-term problems all the time and that's what helps you stand out and contribute to the world?

**Hadley:** I think I've always been fairly long-term focused, but at the same time, I guess that was one of my worries, leaving academia, where I think one of the nice things about teaching a class is every year you're teaching the same thing to a new bunch of students. You get this reset button pushed every year and you've got to start from scratch again. You can't get lost in the clouds.

**Kirill:** In the clouds.

**Hadley:** Leaving academia into this environment where, if I wanted to, all I could do is focus on what's going to be really important in a year or two's time.

But I think the thing that really pulls me back to earth now is interacting with people on Twitter. People tell me pretty frankly all the time—well, not all the time, but some of the time—when I create something that's too complicated for people to understand. Something that makes perfect sense to me because I'm embedded in it all. I'm thinking 60 hours a week about R and how to express my ideas in R, but I still get this feedback: “It doesn't make sense to me.” Maybe it makes me super powerful, but it just doesn't help the average data scientist because it's too—

**Kirill:** Mm-hmm, too specific or too abstract.

**Hadley:** Yeah, too abstract. It's too out there. It's not concrete enough.

## Code as a medium of expression

**Kirill:** Interesting. Sounds like you talk about R like it's a way of expressing yourself. It's like an art form for you. Is that how you see it?

**Hadley:** Yeah, the idea of ggplot2, it's the grammar of graphics. And then in some ways, dplyr is like the grammar of data analysis. So what builds on top of grammars? How do we get to the poetry of graphics or the poetry of data analysis?

I think that being able to express yourself in code, that's such a powerful mindset. Thinking about code as this medium of communication, I think that's a really powerful lens to look at it.

**Kirill:** That's very cool. What are the things painters have? They have a paintbrush and that thing they hold in their hand. I forget what it's called.

**Hadley:** Palette.

**Kirill:** Palette, yeah. It's like your palette.

**Hadley:** A while ago I read about someone—there was a Master of Fine Arts in programming.

**Kirill:** No way.

**Hadley:** Which I thought was fascinating. You study what the great masters have done and copy it and think of it—I don't know. That's going a little too far, I think. But that's such a neat idea to think about code not just as a mechanical telling the computer what to do, but as a means of expressing yourself and creating emotions in other humans.

**Kirill:** Yeah. Have you heard of the ICCC or something like that? It's like the International C Obfuscated something C coding contest?

Who creates the most bizarre C code that actually works? For me, I learned about it maybe 12, 15 years ago and was like, wow, that is art in programming. It's kind of like postmodernism like we have in normal art, when you have very strange-looking things, but they deliver a message. Same thing here: it's an art to code in a very obfuscated way so that it still works, but people don't understand your code.

**Hadley:** Yeah, absolutely. You should start something like that in R. That'd be fun.

## Using the same language for analysis and production

**Kirill:** Here's an interesting question. I think we've touched on this from Arun, but maybe to hit the nail on the head: All I hear is R is for analysis and Python is for production environment. Why can't we create a production environment based on R? How do you see this developing in the future?

**Hadley:** I think you absolutely can create a production environment in R, and lots of big companies do. Last year at RStudio Conf, Jacqueline Nolis gave this really great talk about how they're using R in production. At T-Mobile, they're using it to score millions of events every day. There's plenty of people that are doing this.

Again, I think sometimes the pushback, you hear this from data engineers, they're primarily familiar with Python. They look at R, it looks really weird to them, makes them feel uncomfortable, and they're like, no, I don't want to deal with it. Like Python's the only way you can write production.

**Kirill:** Yeah. Are there any advantages of writing production in R rather than Python?

**Hadley:** I think there's a huge advantage in using the same language for exploration and production because whenever you've got to change languages, particularly if you're now changing people too, as soon as you've got to communicate, oh, this is how I did the analysis, and now me as an R user has to explain it to you, a Python user or a C++ user or whatever, and you've got to reimplement it, the human-to-human communication is so expensive.

**Kirill:** Agree with you. In one role I had to build a statistical model in SQL, which is already funny, right? But that was the constraint at the organization.

Then when I communicated to the production guys, to the IT department, to put it into production, they had their own procedures and like, yeah, no, we can't put it in the way you coded. We have to recode it. Recoding it from SQL back to SQL but in their own way, that was a whole nightmare. There's so much potential for errors along the way.

**Hadley:** You might enjoy the modeldb package, which translates R code modeling specifications into SQL. You can do linear regression; it generates SQL to do linear regression in the database and stuff, which is pretty cool.

## useR and RStudio conferences

**Kirill:** Very cool. You mentioned the RStudio conference. I know you've attended the useR conference. What's the difference between the two and which one would you recommend for our listeners to attend, based on their journey in their career?

**Hadley:** Obviously I'm biased, so I'm going to recommend RStudio Conf. But they are quite different conferences. useR comes from an academic heritage. A lot of the people presenting are from academia. There tend to be a lot more parallel tracks, like, I don't know, six to 10 parallel tracks.

**Kirill:** Wow, that's a lot.

**Hadley:** It's funny that you say it's a lot because the kind of conference that I go to as a statistician is the JSM, and that has like 50 parallel slots.

**Kirill:** How do you choose? Speaking of choice paralysis, how do you choose?

**Hadley:** Ironically, because there are so many choices, you just end up being like, the things that you know are going to be good, so you never try anything new. It's hard to find something.

useR, it's more academic, it's cheaper, tends to be held in universities. It's a little smaller, like 800 to 1,000 people these days. RStudio Conf, much bigger. We're aiming for like 2,200 people maybe this year.

Much bigger. We've gone up to four tracks this year from three tracks in the past, trying to keep it smaller and more focused. It's more of an industry conference, like it's a little, I don't know, it's a little ritzier, like the food's a little better.

But I still think either conference, the best thing about these conferences still—this isn't going to be true forever, but it's still true right now—the vast majority of people attending useR or RStudio Conf are like the only person in their group or their company that's really excited about R. You go from being like, I'm this weirdo that really likes R and no one else likes it around me, to being surrounded by a thousand other weirdos just like you. And that is really fantastic and really fun in both conferences.

**Kirill:** Yeah, that sense of belonging, very important.

**Hadley:** Exactly.

## Giving back through pro bono data science

**Kirill:** Speaking of belonging and community, there's a great question from Desmond. I think you'll like this one because you're highly invested into equality and helping minority groups. Desmond Choi asks: How can data scientists do pro bono work and give back to the community? Faced with unprecedented challenges such as climate change, fake news, growing income inequality, are there datasets which data scientists, both professionals and amateurs, could data wrangle, do EDA, exploratory data analysis, and model to shed insights and contribute to solutions?

**Hadley:** There are a number of really fantastic organizations that can help you if you're interested in doing this. I know DataKind is one. I think it's Data for Good.

**Kirill:** Yep.

**Hadley:** There's another that matches up data scientists who want to give back in some way with organizations doing important work in the world who don't have the budgets to hire really expensive data scientists.

I think that's a really fantastic way to give back as a data scientist, is to find some organization, maybe it's a local organization, maybe it's smaller. I think that's awesome, just help people, help these smaller groups, these nonprofits, NGOs, who have really important data and desperately need the help of data scientists.

**Kirill:** But how do you even approach them? Do you send them an email saying, hey, I'm a data scientist, I'm willing to contribute three hours a week of my time? What kind of work can I do?

**Hadley:** There's a couple of organizations where I have semi-regular calls just to chat with their data scientists and answer any questions that they have. That's how it worked for me. I'm not sure how that would generalize.

I think the other thing you have to accept is that in most of these cases you would be the first data scientist. The first data scientist generally can't do much data science. You're not going to be deploying the latest in deep learning technology. Where you can really provide value is to take those 3,000 Excel spreadsheets they have and get it into one nice, clean CSV file where you can start to turn data into insight.

But I think reaching out to organizations directly or connecting up with DataKind or one of these bigger organizations that provide these matchmaking services is a great way to get started.

## Building supportive communities with R-Ladies

**Kirill:** You yourself, you do quite a lot of work to help communities. I really liked what you said in one interview, that there's a lot of underrepresented groups in data science and there is a way to help everybody feel comfortable in data science and pursue a career there. One of the things you said was to build a nucleus of people who know each other and who can network and support each other. Tell us a bit about that, and what has your experience been with specific groups where you've helped? Have you seen this approach make an improvement?

**Hadley:** I don't know how much I have ever directly contributed to these things, but where possible, where I'm seeing groups of people starting to create some little nucleus, anything I can do to help them, I've tried to do.

I think one of the biggest successes in the R community—and I had very little to do with it—is R-Ladies, because that's gone from a group of five women from various user groups to this worldwide phenomenon that tens of thousands of people are participating in.

I think that finding that core—starting anything new is tough, and having those people around you to keep cheering you on is so important.

I think the other thing that the R-Ladies have done that has really contributed to their success is a focus on process. It's not just about, how do we do a good meetup? It's like, how do we help people create a new meetup that's going to be good?

How do we create a meetup in a box for new meetup organizers? How can we give them some kind of process, some checklist to follow so that they can get started in a way that is most likely to lead to success? I think that, to me, thinking about process, thinking about workflow, that's something I think about in every aspect of life.

**Kirill:** Yeah, that's really cool. Speaking of R-Ladies, have you met Gabriela de Queiroz?

**Hadley:** Yes.

**Kirill:** She's really cool. She's been on the podcast twice now, and last time she was on, it's crazy. They've grown even between the two appearances on the podcast. I think they grew from something like 60 or 70 chapters to 130 chapters around the world, and from 30 or 20 countries to over 40 countries.

They're making huge progress. It is very inspiring, as you say, to observe what impact they're having, and I guess you're right. It's like this model that they provide to people to create these meetups is the key.

**Hadley:** Absolutely. The tools.

## ggplot2 extensions and tidyverse training

**Kirill:** Desmond also had a bonus follow-up question. It's more of a technical one. What are your thoughts on useful but under-the-radar R functions and packages that you personally use quite a bit?

**Hadley:** Again, I don't do that much in data analysis in R. I don't know. I think one of my favorite types of package now are these ggplot2 extensions.

One that I've loved for a long time is ggrepel. Makes it really easy to automatically label points on a scatter plot without all the labels glomming on top of each other. Really useful package.

sf has really revolutionized plotting spatial data in R. Makes it so much easier than it used to be. What's some other ggplot2 extension that I was using recently?

**Kirill:** How does it feel that people are developing these extensions for your original tool that you created a little bit back?

**Hadley:** I find it mind-blowing. The other thing that blows my mind is there's now, like, RStudio offers this Tidyverse Trainer certification, and that blows me away that not only are people learning and teaching my stuff, but now there's a mechanism by which you can be certified as a trainer. Just amazing.

**Kirill:** Wow, that's really cool. Did they get your approval to do that certification?

**Hadley:** Yeah, it's mostly happened without me, but I did look through the exams. Greg Wilson, who was involved in Software Carpentry, was really instrumental in getting this set up as well.

I think it's a really great combination of pedagogy, like how do you teach anything well? How do you teach programming well? Plus the basics of the stuff that I really believe in in the tidyverse.

**Kirill:** Wow, very cool. That's a huge testament, once there's a certification for something that you've created. For sure.

## Breaking into data science with a portfolio

**Kirill:** Thank you for those. Here's a couple career questions. Alexander Perine or Alexander Perine, not sure how to pronounce this correctly. Sorry, Alex.

With data science being the current in-demand career path and all companies starting to employ data scientists, how does someone like myself that doesn't meet the required qualifications on a job posting combat and break into this field? And he specifies that most required qualifications that I've seen are asking for 10+ years of experience and want someone to know just about every program under the sun.

**Hadley:** I think the first thing to remember is that when you're looking at job ads, they often have this laundry list of things that in an ideal world they'd love to have, and just because they ask for that and you don't have it shouldn't stop you from applying. But if you don't have the kind of experience or the credentials that they're looking for, you have to figure out how to sell your skills in some other way.

I personally believe a really good way to do that is to think about building up a data science portfolio, like a website where you can show off some of the projects you have tackled. And I think doing that, to focus on not like, “Oh, I'm an amazing programmer,” or “I know all the latest and greatest deep learning techniques,” but focusing on like, “I'm a problem solver. I can hit the ground running, I can work with your data in whatever crazy format it lives in, I can do some analysis, and then I can explain what I've done to people who are not experts.”

I think if you can build up that kind of portfolio through a combination of writing up case studies of things that maybe you can't share all the details, but you can share the broad outline, analyzing freely available datasets that you're interested in—these days, like the TidyTuesday project, that's a hashtag on Twitter, fantastic way of getting a bunch of little datasets. Just show that you can take some data and do something useful with it.

That's what most companies want at the end of the day, is someone who can work with their data as it is and turn it into some useful insights for the company.

**Kirill:** Yeah, I love that approach. That's something that I also recommend to students all the time: build a portfolio. And you don't even need to launch your own website, which will take you like half a day to put together, or you can even just put it on LinkedIn.

I know plenty of data scientists who—and maybe that's even a better way because, like Randy Lau, Kristen Kehrer, Kate Strachni, Favio Vazquez—plenty of data scientists who post their work, not even like revolutionary packages they build. They post what they're learning themselves, and they post it on LinkedIn, which has a blogging capability now, or on Medium, and then other people get to read it.

Not only can you show that off to employers, potential companies you want to work for, but other people get to read and other people get to learn. How great is that? Even if you don't get a job from it, you've helped like five people learn the language as well.

**Hadley:** Absolutely. And even if no one or hardly anyone reads it, the act of writing up what you've done helps you and improves your communication skills as well.

**Kirill:** Totally agree. Really valuable. And just to add about what you said about the laundry list of qualifications, I would say that a lot of the time these employers unfortunately don't know what they need because data science has only been around, what, like 10 years.

It's not accounting that's been around for hundreds of years, and it's very structured, and you know exactly: I need this accountant, I need a tax accountant, I need, like, an actuarial accountant or corporate accountant. Here it's like you're just shooting into the sky. So you might as well write everything.

Approaching from that perspective, I agree with you. Just apply for the jobs anyway. Have that portfolio, build it up, and eventually you'll get something very, very good.

## Making programming accessible to everyone

**Kirill:** Another career question from Elizabeth West. How will programming literacy shape the future of the workforce?

Should everyone learn to code? How can we create pathways to efficiently translate across the space between those who code and those who don't? Interesting question, touches on what we talked about already today.

**Hadley:** I pretty strongly believe that not everyone's going to become a programmer, but I think everyone should be able to code because it unlocks so much value. There's so many of these little things in my own life that I automate through code. I'm always doing little R scripts that take data out of Google Sheets and do various things, or I could send a bunch of emails with code. The ability to automate these mundane life tasks, I think, is so valuable that everyone should learn it.

**Kirill:** But wouldn't you say asking for everyone to learn how to code is like asking everyone to learn how to dance? Maybe some people are not inclined that way, and they might do it, but it'll be much harder for someone to learn to code than somebody else.

**Hadley:** Yeah, and I think that's fine. I don't know, I think everyone should have the opportunity and be encouraged to learn how to program. If you don't like it, you're not forced to do it. But I do think it is something that's accessible to the vast majority of people.

It's not this thing that can only be done by the intellectual titans. Anyone can code. Not everyone is going to become a great programmer, but everyone can learn a few little useful things that'll solve some problem in their life.

I think to me that's the key to teaching programming to a wider audience, focusing on what are some useful tools that I can give people? That it's not about data structures and algorithms and programming for the sake of programming, but what are some neat tools that I can give people? I think data science is so great for that because everyone has some data that they're interested in, everyone has some website that they read all the time and they'd love to be able to scrape a bit of information off and aggregate it over time and see what's changing.

**Kirill:** Mhm, got you. Very interesting comment on that.

## Data wrangling and statistics in the future

**Kirill:** To finish off, let's talk a bit about some future-related questions. There's maybe three or four questions related to the future. You good to talk about predictions? Do you have a crystal ball, Hadley?

**Hadley:** I do not, but I will try to give predictions that will not be famously wrong.

**Kirill:** Got you. Morgan Mendes asks another question: What will be the most challenging aspect of learning data science in the future?

**Hadley:** I think it's going to stay what it is today, which is wrangling crazy data formats into something that makes sense for you. I think that's always going to be hard.

**Kirill:** Got you. Next question from Martin Chemka: Given the rise of fake news, deepfakes, and the reduction of trust in data science, will statistics be useless in the future and will we just rely on intuition or truthiness?

**Hadley:** I don't think so. I think that statistics and data science and thinking rationally, those are the key tools in the fight against fake news and meme things and listicles. It's hard, the brain has so many shortcuts. Your brain always wants to do the minimum amount of thinking to solve a problem, and I think statistics and data science, that's part of training your brain to look a little deeper and to consider things a little more fully.

**Kirill:** Mhm, mhm. But on the other hand, they're also the tool of the perpetrators, right? Like the statistics and data science and AI.

**Hadley:** But there's lies, damn lies, and then there's statistics. People have been saying this for the last 200 years. I don't think that's anything new.

**Kirill:** Got you. Another one from Jennifer Cooper: One thing we should all be doing to make sure we are ready for the future of data science and machine learning? What is that one thing in your perspective?

**Hadley:** I don't know. I'll give you two things.

**Kirill:** Okay.

**Hadley:** Learn to program and learn the idea of tidy data or normalized data. Learn how to collect data in a form that can be easily analyzed later on.

## What’s coming in dplyr 1.0

**Kirill:** Fantastic. There's another question here about the future from Ashish: How does the future look for R? But we already spoke about that in a way. I'll rephrase that to: What is the one thing that you're most excited for R in the coming future?

**Hadley:** I'll tell you what I'm most excited about right now, which is in the very near future: we're currently working on a big release of dplyr. We're going to be releasing dplyr version 1.0, hopefully in March. There's a lot of really cool stuff that's happened behind the scenes.

We've understood there's this crazy idea that you can have a column of a data frame that is itself a data frame, which seems like a crazy idea and it kind of is, but it's sort of like a data structure. It's unlocked a bunch of potential in dplyr, making things a bunch more flexible so you can express more ideas more succinctly with fewer functions.

I'm really excited about this release. It's going to be a big release. Hopefully it gives you more power and it will be easier to use, easier to learn in the long run, which is always the thing that makes me most excited.

**Kirill:** Wow, that's really cool. This is a great spoiler. I think this podcast will come out just before that then. Awesome.

We're done with all the questions, and thanks for staying on the show for a bit longer than our usual hour. It's been really exciting.

Hadley, huge respect for everything you do, and there's plenty of fans in our network and I'm personally a fan. I have your ggplot2 book. I learned a lot from you. Please keep doing what you're doing. You're a great contributor to the community. Amazing, amazing work. Thank you so much for everything.

**Hadley:** Thanks so much for having me.

**Kirill:** Have a fantastic time in the US and speak to you some other time.

**Hadley:** Yeah, thanks.

**Kirill:** Thank you everybody for being part of our conversation today with Hadley. I hope you enjoyed it as much as I did and learned a lot of new things from Hadley.

My personal favorite was the way that Hadley thinks about the language and his advice about looking at things from a fresh perspective, like forgetting what you did in the past and looking with a new mindset at the same problems and coming up with different solutions. I think it's worked really well for him and we can see the results. They're impacting all of us, impacting the world. That is something that we can all take away and apply in different areas of our careers and even lives.

On that note, make sure to follow Hadley on social media. You can follow him on LinkedIn and Twitter. On Twitter he has almost 100,000 followers. By the time you're listening to this, it probably is 100. If it's not, let's push it to 100,000.

Of course, check out RStudio if you haven't yet. Hopefully you're inspired to check RStudio and some of the different packages Hadley is working on.

As usual, you can find all of the links and materials mentioned on the show in the show notes at superdatascience.com/337. There you will also find the full transcript for this episode.

On that note, if you know somebody who is interested in RStudio, who's a fan of RStudio, who likes Hadley's work, who is following Hadley, then give them the gift of sending this podcast. Send them a link to this podcast so they can also listen and learn from Hadley. It's very easy to share. Send them the link superdatascience.com/337.

Once again, thank you so much for being here today. I look forward to seeing you on the next episode, and until then, happy analyzing.
