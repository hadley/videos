# Episode 337: Integration and Future of R and Python

This is episode number 337 with Chief Scientist at RStudio, Hadley Wickham. Welcome to the Super Data Science Podcast. My name is Kirill Eremenko, Data Science Coach and Lifestyle Entrepreneur, and each week we bring you inspiring people and ideas to help you build your successful career in data science. Thanks for being here today, and now let's make the complex simple.

This episode is brought to you by Super Data Science, our online membership platform for learning data science at any level. We've got over 2,500 video tutorials, over 200 hours of content, and 30-plus courses, with new courses being added on average once per month. So all of that and more you get as part of your membership at Super Data Science. So don't hold off, sign up today at www.superdatascience.com, secure your membership, and take your data science skills to the next level.

Welcome back to the Super Data Science Podcast, everybody. Super excited to have you back here on the show. Today we have none other than the legendary Hadley Wickham. This is a person who doesn't need much introduction.

He's the author of ggplot2, of dplyr, of tidyverse, of many, many, many R packages. He's a professor. He recently received the COPSS Award, which is a very prestigious award. It's the equivalent of the Nobel Prize for statisticians. It's the first time in history it's been awarded not for theoretical development in statistics, but actually for software development.

This is a person with tens of thousands of followers online, who's written multiple books, makes appearances at conferences, and runs presentations. Hadley is one of the key people driving RStudio and the R programming language forward. So very, very excited. I was very excited to talk to Hadley, and we covered off a lot of topics.

So we talked about packages in R and how they compare to Python, and specifically we talked about the differences between R and Python. I learned quite a lot of new things for myself. Production development in R, looking at things from a fresh mindset, different conferences. We talked about the useR! conference and the RStudio conference.

And then I actually posted on LinkedIn a request for questions for Hadley, and quite a lot of questions came in, so I asked them, and you will get to hear not just what I'm interested in learning from Hadley, but also what your peers, other fellow data scientists listening to this show, are interested in hearing from Hadley. So you will get answers to a lot of those questions, which are diverse, ranging from the questions about the future to career questions to more technical questions to community questions.

Well, to sum it up, it was a lot of fun having Hadley on the podcast. I learned a lot, and I'm sure you will learn a lot too from one of the most influential people in data science right now. So without further ado, I bring to you Chief Scientist at RStudio, Hadley Wickham.

Welcome back to the Super Data Science Podcast, ladies and gentlemen. Super excited to have you on the show, and today I have a legendary guest, Mr. Hadley Wickham is with us today. Hadley, how are you going?

Good, thanks. How are you?

I'm very good, very good. And you are in Houston today. When was the last time you went to New Zealand?

I was just there in—I can't even remember what month it was. In early December.

Early December? Oh, that's really cool. I was there end of November, early December as well. I got to say I love your country. It is just the most beautiful place, especially out of like last year I did North Island at the start of the year and South Island at the end.

Like they're both beautiful. North Island is by far my favorite. It's just incredible. Like how come is it so beautiful all the time?

Yeah. I don't know. It is beautiful. The downside is it's just like so far away from the rest of the world.

Yeah, yeah, I guess. I guess maybe that's a tradeoff that you have. But it's like so neat, like driving from Auckland down to Hobbiton and from Hobbiton down to Rotorua. It's just like everything is lined up.

Every single bush, every single tree is in a line. It's just incredible, and the hills. Have you been to Hobbiton yourself?

I have not. I grew up in Hamilton, so it's actually fairly close to where my parents live, but I have not visited.

Are you keeping it for later?

Possibly never.

Oh, okay, gotcha. Well, just wanted to mention that it's a really, really cool country, and if anybody listening hasn't been to New Zealand, highly recommend. Very exciting. But you're now in America. How long have you been in America for?

I think it's coming up like 15 years.

15 years, wow. So since you went to do your PhD there, you've stayed there?

Yeah, that's right.

Mm, and how do you like it there?

Yeah, I don't know. It's kind of like home, and now I feel like I'm sort of a New Zealand/Texan now. I became a citizen two years ago, so—

Wow, congrats.

—kind of made a life here. So I still miss New Zealand, but now when I go back to New Zealand, there's things about here I miss as well.

Gotcha. And so you've moved around the US quite a bit, haven't you?

Not too much. I lived in Iowa for my PhD, and then I've been in Houston for like the last 10, 11 years.

Okay, gotcha. I was listening to a podcast with you recently, and it was interesting to find out that ggplot2 actually came out of—not the main reason for your PhD. It was just like a side effect of your PhD, and then you switched your PhD to work on that. Is that the correct story?

Yeah, so I mean, I wouldn't say switched so much as it was just something I discovered in the course of my PhD. So the funding for my PhD was—I did a consulting assistantship, which meant that I would help PhD students from other departments do their statistics.

And like in the course of that, it just really brought home to me that often the modeling part of the problem just felt like this easy bit you did at the end after you've done all this like data munging and done a bunch of visualizations to figure out what's actually going on, then you could do the model. But it just felt like that modeling wasn't the hard part, which is really weird to me because that's what I'd always sort of been taught in all my classes, that, you know, modeling was hard.

Mm, yeah, and I think that's the case with most data scientists listening to this, that we spend 70 to 80%, at least from my experience and from some of our students' experiences, that we spend 70 to 80% of our time just preparing the data. Why do you think that is the case?

I don't know. I think part of it is just that most data is not collected for the purpose of analysis. And so a lot of the time you are analyzing data that's been collected for some other purpose, for some other set of constraints.

Like it wasn't collected to make your life easy. It's collected for some other purpose, and now you're trying to get some other value out of it. And I think that just means like, you know, part of the process is just like getting to grips with how the data is and figuring out how to get it into the form that would be most useful for you.

Mm-hmm, mm-hmm. And so you have two creations there in that space. You have ggplot2 and at least two, and you have the whole tidyverse and also dplyr. So like in what sequence did you come up with these? Because they all kind of address the same issue.

ggplot2 allows you to visually see the data and helps you like explore and see any outliers or patterns in advance. dplyr allows you to like help you work with the data actually better and put it especially into, like, link it up with structured data sources. And then finally like the tidyverse is just a whole collection of things. Like in which order did they come about?

Kind of like a little backwards. I mean, I think, you know, ggplot2 was really my kind of first major package. Like I'd used the visualization tools in R before, which, you know, were pretty good, but I found them kind of like there were just like a few things that I found really hard to do. And so, you know, then I worked on ggplot2, and it made those hard things much less difficult, and kind of then a new set of things like bubbled up to being more challenging.

I think one of those things that was particularly challenging was like getting the data in kind of the right format, like this idea of tidy data, which I can now explain really easily. You want the columns in your dataset to be variables.

And I think that that's really natural to you if you're a statistician or a data scientist, but it's not something that people are born knowing. And so a lot of data you'll get is in some other format. You'll look at it and you'll be blown away by how crazy that format is, but it makes sense to the person who collected it, and you've got to get it into that form. So then I spent this time working on reshape, and then reshape2, and then tidyr, that helps with that.

But can you use an example? What data where columns are variables? How can that not be the case?

So one dataset I still vividly remember from my time at Iowa State, the columns were actually days. So each column was like one day when the PhD student had gone out into the field and recorded something. And so then the column headers are like January 1st, February 1st, March 1st. And, you know, that's a fine way to record the data, but it's really, really difficult to analyze it that way because you want one column that's like date, and you want another column that's the thing you actually measure.

Yeah, gotcha. So it's kind of like an unpivoted view would be human friendly but not machine friendly.

Yeah, exactly. Or like recording friendly but not analysis friendly.

Oh, yeah, yeah, gotcha. Oh, I can see how that would be useful, extremely useful in the case of research because, as you just pointed out, it's easy to record that way. It's much harder to record the—

Yeah. And so I recently gave a talk about this in Australia, and so I actually kind of remembered this and I went back and looked at the code, and I was like, I don't know, maybe I wrote 50 or 60 lines of R code, like a bunch of functions, a bunch of for loops. It was a real sort of programming challenge to get the data in the right format. And then I rewrote it using some of the tools I've been working on lately out of the tidyr package, and it's like six lines of R code now. And I think it's not just the number of lines of code, but it's that kind of mindset. It's not like a programming problem anymore. It's now like a data science problem when you're thinking about how do I pivot this data into the form that I actually want.

Mm-hmm, mm-hmm. Interesting. Yeah, and on one of your talks you also mentioned that SQL hasn't been changed in like 30 years, and so even though it's very broad and powerful, the amount of data we have now and the veracity of data should inspire different ways of thinking about it. Is that something behind your dplyr package?

Yeah, absolutely. I mean, SQL is, you know, it's an amazing language, and the fact that it's, I guess it must be coming up on like, what, 40-plus years old, and it's still being used by hundreds of thousands of people, it's incredible.

And I still feel like, I don't know, I still feel like it's very arrogant of me to claim that dplyr maybe might be better than SQL in some ways, but I think it is because it's trying to solve a much, much smaller problem than SQL is trying to solve. With SQL, the goal is to be able to handle very high throughput of data, capture it reliably, and handle all sorts of problems, whereas I think the problems of data science, at least the problems that I think about the most, are a little bit simpler.

You've just got maybe one to five different tables of data. You've got maybe 20 variables. You might have hundreds of thousands or millions of observations. So your data is very long, but it's typically quite narrow, and it's not changing that often. Maybe it's changing every hour, every day, but it's not changing every millisecond.

And so I think whenever things like that, these sort of fundamentals change, I think you can rethink the language and the interface. And of course we've learned a bunch about programming and programming languages in the 40 years since SQL has been around. So I think there's some really nice things about dplyr that just make life a little bit more pleasant.

Mm, gotcha. Speaking of data science, how would you define data science? Curious to get your thoughts on that.

So, I mean, my definition is like data science is data analysis by programming, which of course kind of begs the question of what data analysis is. And so I think of data analysis really as sort of any activity where the input is data and the output is understanding or knowledge or insights. So I think of that pretty broadly, and then to do data science, you're not doing it by pointing and clicking. You're doing it by writing some code in a programming language.

Interesting, interesting. I guess our definitions would differ on that a little bit because for me data science is like, for instance, somebody who can't program and is just really good at communicating insights to business decision makers or government decision makers, I would call that person also a data scientist. But in your definition, I would be more of an analyst.

Yeah, I think being an analyst is not a bad thing. It's just different, using a different set of tools, and that's a really important set of tools, and the ability to communicate what you've discovered is incredibly, incredibly valuable. I just wouldn't call that person a data scientist in my personal definition, for whatever that means.

Okay, okay, gotcha. All right, very, very cool. And speaking of dplyr, I wanted to ask you, I'm guessing the alternative in Python would be pandas. Any comments on how the two compare?

Yeah, so it's sort of interesting. I think one of the things that's kind of interesting about Python versus R as a language is that because of the design of the language of Python, there's these sort of subtle pressures to have kind of larger, more monolithic packages. In some ways, pandas in Python is actually equivalent to dplyr and tidyr and readr and a handful of other packages in R. It's a much, much bigger tool.

And you can see kind of the same thing with scikit-learn. You've got scikit-learn, which is equivalent to maybe 10 or 20 different modeling packages in R. I think this is sort of interesting because it's both a strength and a weakness. It's great to have these sort of single artifacts that have a unified vision. They can be much more consistent internally, but it's harder to kind of grow them over time. It's harder for people to contribute just pieces of functionality or experiment.

So I don't know. That's one of the things I find really interesting about the differences between Python and R. And the other thing I think is really interesting is the Julia community. Julia as a language in many ways is kind of more similar to R than to Python.

And there's a really nice talk, I forget the name of it, at JuliaCon about this kind of idea that when you're used to languages like Python, there's a surprisingly high amount of code reuse in Julia because of the way the object-oriented programming is designed, which makes it much easier to kind of reuse code across package boundaries, which I think is really, really interesting.

That's in Julia?

Yep. And then R basically is the same. It uses a style of—I mean, the basic difference is in most object-oriented languages like Python, methods belong to classes or to objects. But in R and Julia, methods belong to functions called generic functions.

And that sort of seems like such a subtle distinction, but somehow that makes it much, much easier to share code across packages because one package can provide the definition, the interface of a function, and many, many different packages can provide implementations for different types of object. And that seems to be a really good fit for data science somehow.

Interesting, but in Python couldn't you just take an object and have like a dummy object with just the function inside and use that to define it the same way as you do in R?

Yeah, I mean, you can kind of work around it. You know, it's not like this is something that's impossible to do. Just what's kind of easier and what's harder in the language.

It's just like a little bit higher friction, and you've got to use like this sort of inversion of control type techniques to compose it that way.

Interesting. Wow, I didn't know that. That's very, very cool kind of like core difference that then goes into various things. I'm just curious, like how often do you use Python yourself? Like everybody knows you're like one of the most famous R users on the planet, but how often do you open Python?

I mean, basically never. I never write code in Python. I try and read like a moderate amount. I'm always kind of looking to see what's happening in the Python ecosystem, how people like expressing themselves, just to see what's going on, what ideas can we kind of take and what ideas can I steal.

But, you know, so I read Python. I like to kind of keep an eye on Python and Julia and what's going on in Rust. Not like I'm kind of following every detail, but just kind of keeping an eye on what are the hot new exciting programming languages people are excited about at the moment.

Mm, yeah, it's interesting that I also heard you say one of your, I guess, dreams or wishes for the next five years is to find better integrations between R and Python. Could you talk a bit about that? Like what's the purpose of bringing these two languages closer together?

Yeah, so I think one of the things that's kind of interesting to me about R and Python is that the way you write really, really fast Python code is basically the same way you write really, really fast R code, i.e. you just write C code. That's like a little bit of a simplification, but I think a lot of the really high-performance computing in both R and Python is implemented in C, and both R and Python have really good tools to talk with C.

And if that's the case, like why not team up? Sure, R programmers and Python programmers see the way that programs kind of interact and compose a little bit differently, but if the underlying engine is the same, it just seems to make sense to kind of share that effort.

And that's one of the ideas behind the Arrow project, which Wes McKinney's working on. Like let's team up. Let's put a bunch of thought into the underlying design of the memory, the data structures in memory, the C and C++ code, and then let's provide interfaces for R and Python so you use whatever makes you most effective as a data scientist.

Mm-hmm, mm-hmm. That's the one actually somebody mentioned. So I posted on LinkedIn that we're going to have this interview, and quite a few students, like over a dozen students, posted questions for you. And one of them was actually about that, that you're working with Ursa Labs on this Apache Arrow project. So how's that going so far?

So, so far I have not been doing much work on it, but that's one of the things I have planned for this January, is to start working with the Ursa Labs team on an Arrow backend for dplyr. Because one of the things that I think is particularly neat about dplyr is it kind of separates out the interface of the way you describe the operations that you want to do to the dataset from the actual implementation.

So dplyr has this native R backend that works on data frames. It's got a backend that translates dplyr code to use data.table, which is another really fantastic data manipulation package in R. And it also can convert your R code into SQL code so you can work with a database.

But the next step is to do the same thing for Arrow so you can write dplyr code, the same dplyr code you're used to. It gets translated into calls to Arrow, and then that works on this shared memory data structure where the data could be, you could be working simultaneously, potentially and eventually, on the same dataset in R and in Python at the same time.

Mm, but wouldn't the whole notion that in R you have vectorized, you know, just like the whole vectorized structure of R, wouldn't that get in the way of like ultimately integrating the two languages?

I think for most kind of data scientists, most of the tasks that data scientists do, that kind of vectorization actually helps you because you end up writing kind of higher-level statements of intent. And that's generally easier to optimize or translate into some other language.

Like when you're working with low-level kind of for loops, for loops are a very, very general tool, so you've got to apply a lot more thinking and smarts to be able to translate for loops into something that is really efficient in another language. Whereas when you're working with these kind of vectorized operations like sums and ranks, there's maybe, I don't know, 30 or 40 of these kind of vectorized operations that allow you to solve, I don't know, 90%, 95% of the challenges you face as a data scientist.

And so I think this works really well for data science. It doesn't, I think, work well as a general kind of programming tool, but for data science somehow I think that just this idea of vectorized functions kind of matches the problem well enough that it works out pretty well.

Mm-hmm, okay. Okay, yeah, no, I agree with you. I think that in many cases the vectorization of R can be beneficial, more beneficial to data science specifically. However, it's just the question of, like, I'm curious, how do you reconcile that with Python that doesn't have that vectorization? Like is it a major roadblock in this project that you're undertaking?

I don't think so. It's basically because it's sort of easier to translate vectorized to non-vectorized code because basically all we have to do is add a for loop. But going in the opposite direction is much, much harder.

Like if I wanted to translate Python code into the R equivalent, I think that would be really challenging because, you know, just because for loops are so general, it would be very challenging to kind of translate them back into the equivalent efficient R code. But going from R to Python is much simpler because you tend to have kind of higher-level expressions in R.

Mm-hmm, mm-hmm, gotcha. And in one interview you actually said that you see a company in the following way: that the data science team uses R and the data engineering team uses Python. And we're kind of like going into more and more of a world where like even—oh, by the way, I mentioned this before the podcast, but I want to say it again for everyone who's not aware: congratulations on the COPSS prize. That's a huge, huge accomplishment. Like how did you feel about that?

I mean, that was fantastic. Just, I mean, obviously it was a great kind of recognition of my work, but I think the thing that was particularly exciting was I'm the first kind of non-theoretical statistician to win it. If you look at the previous winners, they've all contributed to statistics by proving theorems, basically.

And it's very clear that that is not what I do. So I think it was a really neat kind of signal from the statistics community that programming in data science is important, is really a core part of statistics too.

Yeah, and I've heard it's like an equivalent of the Nobel Prize for statistics, so huge accomplishment. And what I was going to actually say is that's what I've heard you say before, that it's an interesting shift that the COPSS prize was given not for theoretical development in statistics, but rather it was software and like product development in programming.

And so the question I had was, like, you see R being used by the data science team, Python more by the data engineering team. How can we actually use R for developing software, developing products, or is it purely going to stay as like an analytical tool?

So I think you definitely can use R to develop products, and people do. I think you mostly see this kind of split not due so much to the fundamental differences between R and Python as programming languages, but more in terms of the background of people involved and where the communities have spent their effort over the last 20-something years.

So that people with existing expertise in DevOps coming now to apply their skills to data science, they already know Python and they want to keep using it. I think a lot of it is as simple as that.

And so part of the reason that Python feels really natural in production is that so many people have already put it in production. There's a lot of existing knowledge in the community. Like, no one ever got fired for using Python kind of thinking. I'm sure people have, but it seems like a safe language now.

Whereas R, lots of companies are using in production now, but still the understanding and the knowledge has not percolated out into the community so much. And that's something we really think a lot about at RStudio: how can we help people to put their R code into production more robustly?

So what's the plan? How do you think you'll tackle that?

So there's a few different teams working on this. One way we tackle this is RStudio makes money by selling software, and one of the tools we sell is called RStudio Connect. And basically it just makes it really, really easy to deploy R code so it runs robustly in the same environment, day after day after day.

One of the ways my team is working on that problem is, I think there's a switch in mindset from going from analysis and exploration to production, that you have to stop thinking about this very general “What the heck is going on with this data and how do I uncover the important signal as quickly as possible?” to thinking about “How do I write code that is going to work day in, day out for the next couple of years?” And I think there's some sort of mind shift there.

There's definitely different features of the language that naturally help you think in one of those mindsets, but also, whatever language you're in, I think acknowledging that there's different techniques, different approaches that you want to tackle.

And so one of the things that my team thinks about is, how do we help R users who typically don't have a software engineering background? How do we give them the key skills of software engineering? How do we help them learn about whether it's peer programming or source code control or test-driven development? How do we give them the key tools of a software developer?

They're never going to become the best software engineer in the world, but how can we give them the key tools to start thinking about writing robust, production-ready code?

And would you say that's an important skill to have for a data scientist?

I think so. I think you're always better off getting really good at one thing and then expanding your skill set to become better and better at other things, rather than being mediocre at a bunch of things. So I don't think you need to feel bad if you don't have a bunch of software engineering skills, but I think that is something that over time, if you develop those skills, that really increases your impact as a data scientist.

Okay, yeah, gotcha.

You know, improving your communication skills does as well.

Yeah, it's kind of like we live in a world where analysis allows you to extract insane insights, but at the same time I would say software development is a skill that allows you to build leverage so that then you can impact not just one company or one organization or a small group of people, but you can scale your impact to hundreds of thousands and millions of people. Like, if you know how to write good software that is going to be used worldwide or is just going to keep working in the background and can scale, that's how you scale your impact.

Yeah, absolutely. And I think that's something I tell people in academia as well. If you really want to have an impact on the world, I think writing high-quality software that people actually use is just as impactful, if not more impactful than writing papers that get a ton of citations.

Yeah, totally agree. As I mentioned before, I posted a question on LinkedIn for people to ask you questions, and we've got quite a few come in. Would you like to go through them and just do a rapid fire?

Sure.

All right. So Jennifer Cooper asks, if faced with a choice, why should someone choose R over Python?

So I think R, it's an obvious choice. If you've never programmed before, I think you can learn data science in R and then you could learn how to program in R. I think the other reason to choose R: fantastic community online, a bunch of people really excited that you're learning R and happy to help you out.

Fantastic, great answer. Another one from Jennifer Cooper: what does the future look like for coding languages like R given the rise of automated ML and drag-and-drop tools?

I think they're going to remain strong. I am pretty skeptical about drag-and-drop tools because the hard part about programming is not typing. The hard part is not that you're typing words rather than dragging things and connecting with lines. It's figuring out what those connections should be, and programming languages just give you this fantastic set of tools for sharing and critiquing that you just cannot get with drag-and-drop tools.

But wouldn't you say drag-and-drop is just a faster way to get insights?

I mean, the other problem with drag-and-drop tools is you're fundamentally constrained by the author of that tool. You can only do the things that they want to be easy. Whereas with a programming language, some things are easier, some things are harder, but you're never fundamentally stopped from doing something.

So I think in any drag-and-drop, in any kind of GUI tool, you always get to a point where you're like, “Oh, I really would like to be able to do this thing that really makes sense for my analysis,” and there's not that widget, so you're stuck.

That's true, or getting to that widget—I'm learning right now a very advanced level of Tableau, and getting to that widget, you can get there, but you have to know extremely advanced features and concepts. Whereas in programming, as long as you know how to program it, you know you're going to get there eventually somehow.

And then the other great thing about programming is, once you've solved it for today's dataset, you can apply it to tomorrow's dataset just as easily.

Yeah, and then you can turn it into a package and then release ggplot2.

Exactly. Something like that.

Okay, another, third one from Jennifer Cooper: what is your advice to someone learning R who may be overwhelmed by all the syntax, libraries, and modeling techniques? Any tips, tricks, shortcuts to remembering it all?

I think some of it you just have to accept: you're not going to remember it all, and that's fine. It's just like learning a new human language. It takes a while before you can become fluent, and there's no way around that. It happens to everyone, so don't feel despondent.

Don't blame yourself that you're too dumb to remember this. Absolutely everyone has to go through that. I think doing some structured practice can help, like doing sort of flashcard stuff where you just practice that one aspect of recall can be valuable.

I think the other thing that can be really valuable is find some people to walk down the road with you, so you've got friends, you've got colleagues who are struggling the same as you, who can commiserate with you when things are going badly and can celebrate with you when things are going great.

Yeah, I agree. It's a long journey, but it's worth getting there. A question from Morgan Mendez, an advanced data scientist who's actually been on the podcast just recently: what is your preferred method of multidimensional analysis?

I don't know if I have a preferred method of multidimensional analysis. I mean, this is a little bit of a glib answer, but I would just always start with visualization, just to get a sense of what is actually going on with this data, because I don't know.

I think if the kind of first five discoveries of your data analysis project are not data quality problems, that just means there's data quality problems you have not discovered. So, like, really figuring out what the heck is going on with the data first before you do any kind of formal modeling.

Okay, gotcha. You wouldn't, like, jump into dimensionality reduction before discovering your dataset?

Yeah, absolutely not.

What if you have so many dimensions that, like, it's just really hard to even guess where to start visualizing?

Yeah, I mean, that's basically a problem that I do not have, so I do not have any good advice. You know, I think in that case dimensionality reduction can be really useful. You just have to be a little skeptical, you know, take it iteratively, do some reductions, like look for the weird points, trace them back to their original variables. Like, do those variables make sense? Like, are they looking really weird because NAs have been stored as -999? Like, that's the sort of stuff you need to be thinking about, like, very early on.

Mm-hmm, gotcha. Why did you say you don't usually have that problem?

Just because of the type of problems I normally work with. Like, you know, I'm not a data scientist anymore, really. I'm someone who develops tools for data science, so I'm mostly playing around with, like, datasets that are interesting to me, which, you know, tend to have, like, maybe 10 or 20 or 100 variables, but not like thousands or tens of thousands.

Mm, interesting. I was actually going to ask you that. This is a question that came to my mind. Like, I was listening to a podcast with you, then reading an interview with you, and I just thought, like, you're just constantly coming up with these new things.

Like, now you're working on dtplyr, so not just dplyr but dtplyr, which sounds like a super exciting project. Like, you have to have a different kind of mindset. Like, I don't know. Like, I could maybe randomly come up with one of these ideas, but unless I look at R from a completely different perspective to what normally people see in it, I wouldn't be able to keep coming up and improving these ideas. And, you know, no wonder you got this prize, no wonder, like, you're so recognized. Like, is there a secret? How do you do this?

I don't know. I think, like, part of it is my long-term memory for things that I've done is, like, quite surprisingly terrible. And so that, like, kind of means that I can attack the same problem with a fresh kind of view because I've forgotten what the heck I did last time. Sometimes it's kind of embarrassing, like I ask the same question again and again and again, like, with sort of a two-year—

Yeah.

—interval between it. But I think, like, somehow it's part of that. I think one of the challenges is, like, how do you avoid becoming sort of trapped by your success? Like, how do you make sure, like, the things that you've done in the past that have made you successful—you can't just keep doing them again and again and again and hope to continue to be successful.

It's like this sort of model retraining thing, right? You can't just fit a model and then expect that model to keep on working year after year after year. Somehow you've got to, like, think, like, what has changed in the world since I last tackled this problem? How can I, like, come at it with a fresh mindset and maybe tackle it in a new way? You know, that's all sort of very vague. I don't know if I have any, like—

No, that's really good. I love that answer. Now I have something to tell my girlfriend next time she says, “You keep forgetting everything.” I'll say, “Well, I'm just following Hadley's advice.”

Oh, that's awesome.

But I get your point. Would you say that is a useful skill, to look at things from a fresh perspective, even though it's going to put you behind in terms of, like, how quickly you can address a problem? But do you think that would be useful for data scientists as well?

Yeah, yeah. No, absolutely. I mean, that's this balance: like, you don't want to be doing this all of the time. Like, there's always this sort of balance, I think, of being successful in the short term and being successful in the long term.

Like, if you just optimize for being successful in the long term, like doing the, you know, the thing that your boss wants you to do by tomorrow, like, in the long run you're not successful. But if all you do is think, well, like, where do I want to be in five years' time? I want to focus on that. I just want to be learning the stuff that's not going to pay off for two or three years. If you do that, like, you know, you fail in the short term because you've lost your job, because you've missed all these important deadlines.

So kind of getting that balance right, but I think it's really important to, like, carve out time where you're not just, like, solving today's problem. You're thinking about, like, trying to take a step back and saying, well, like, how could I be doing everything that I'm doing more efficiently?

Mm, interesting. You speak of balance. Would you say you struck that balance, or would you say you went in the extreme to the other side of the spectrum where you're, like, just thinking about long-term problems all the time and that's what helps you stand out and really, you know, contribute to the world?

I think I've always been fairly long-term focused, but at the same time, yeah, I guess that was sort of one of my worries, like, leaving academia, where I think one of the nice things about, like, teaching a class is, like, every year you're teaching the same thing to a new bunch of students. So you get this reset button pushed every year and you've got to kind of, like, start from scratch again. You can't, like, get lost in the clouds. And I think, like, that was one of the—

In the clouds.

Like, you know, leaving academia into this environment where, if I wanted to, all I could do is focus on, like, what's going to be really important in, like, a year or two's time.

But I think the thing that really kind of pulls me back to earth now is, like, interacting with people, like, on Twitter who are, like, you know—people tell me pretty frankly all the time, well, not all the time, but some of the time, like, when I create something that's, like, too complicated for people to understand. Like, something that makes perfect sense to me because I'm, like, embedded in it all. I'm thinking, you know, like, 60 hours a week about R and how to express my ideas in R, that I still get this feedback: “It doesn't make sense to me.” Like, maybe it makes me super powerful, but it just doesn't help the average data scientist because it's too—

Mm-hmm, too specific or too abstract.

Yeah, too abstract. Yeah, it's too out there. It's not concrete enough.

Interesting. Sounds like you talk about R like it's a way of expressing yourself. It's like an art form for you. Is that how you see it?

Yeah, I mean, you know, the idea of ggplot2, you know, it's the grammar of graphics. And then in some ways, dplyr is like the grammar of data analysis. So, like, you know, what builds on top of grammars? Like, how do we get to, like, the kind of poetry of graphics or the poetry of data analysis?

And I think that, like, being able to express yourself in code, like, that's just such a kind of a powerful mindset. Like, thinking about code as this medium of communication, I think that's a really powerful kind of lens to look at it.

That's very cool. It's like your—what are the things painters have? Like, they have a paintbrush and that thing they hold in their hand. I forget what it's called.

Palette.

Palette, yeah. It's like your palette.

Okay. Actually, a while ago I read about someone—there was, like, a Master of Fine Arts in programming.

No way.

Which I just thought was sort of fascinating. Like, you know, you study what the great masters have done and kind of copy it and, like, think of it just—I don't know. Like, that's going a little too far, I think. But that's such a neat idea to think about, like, code not just as a sort of mechanical telling what the computer to do, but as, like, a means of expressing yourself and, you know, creating emotions in other humans.

Yeah. Have you heard of the ICCC or something like that? It's like the International C Obfuscated something C coding contest?

Like, who creates the most bizarre C code that actually works? Like for me, I learned about it maybe 12, 15 years ago and was like, wow, that is art in programming. It's kind of like postmodernism like we have in normal art, you know, like when you have very strange-looking things, but they deliver a message. Same thing here, like it's an art to code in a very obfuscated way so that it still works, but people don't understand your code.

Yeah, absolutely. You should start something like that in R. That'd be fun.

Okay, here's an interesting question. I think we've kind of touched on this from Arun, but maybe just to hit the nail on the head: All I hear is R is for analysis and Python is for production environment. Why can't we create a production environment based on R? How do you see this developing in the future?

Yeah, so I think you absolutely can create a production environment in R and, you know, lots of big companies do. Last year at RStudio Conf, Jacqueline Nolis gave this really great talk about how they're using R in production. At T-Mobile, you know, they're using it to score millions of events every day. There's plenty of people that are doing this.

Again, I think sometimes the sort of pushback, you hear this from data engineers, they're primarily familiar with Python. They look at R, it looks really weird to them, makes them feel uncomfortable, and they're just like, no, I don't want to deal with it. Like Python's the only way you can write production.

Yeah. Are there any advantages of writing production in R rather than Python?

I mean, I think there's a huge advantage in using the same language for exploration and production because whenever you've got to change languages, particularly if you're now kind of changing people too, as soon as you've got to communicate, oh, this is how I did the analysis, and now me as an R user has to explain it to you, a Python user or a C++ user or whatever, and you've got to reimplement it, the human-to-human communication is so expensive.

Agree with you. In one role I had to build a statistical model in SQL, which is already funny, right? But that was the constraint at the organization.

And then when I communicated to the production guys, to the IT department, to put it into production, they actually had their own procedures and like, yeah, no, we can't put it in the way you coded. We have to recode it. And just recoding it from SQL back to SQL but in their own way, that was a whole nightmare. There's so much potential for errors along the way.

Yeah, so you might enjoy the modeldb package, which actually kind of translates R code modeling specifications into SQL. So you can do linear regression; it generates SQL to do linear regression in the database and stuff, which is pretty cool.

Very cool, very cool. And you mentioned the RStudio conference. I know you've attended the useR conference, useR or user conference. What's the difference between the two and which one would you recommend for our listeners to attend, you know, based on their journey in their career?

I mean, obviously I'm biased, so I'm going to recommend RStudio Conf. But I mean, they are quite different conferences. So useR kind of comes from an academic heritage. So a lot of the people presenting, you know, are from academia. There tends to be a lot more parallel tracks, like, I don't know, six to 10 parallel tracks.

Wow, that's a lot.

It's funny that you say it's a lot because the kind of conferences as a statistician that I go to is the JSM, and that has like 50 parallel slots.

How do you choose? Speaking of choice paralysis, right? Like how do you choose?

Yeah, I mean, ironically, because there are so many choices, you just end up being like the things that you know are going to be good, so you never try anything new. It's hard to find something.

So useR, it's more academic, it's cheaper, tends to be held in universities. It's a little smaller, like at sort of 800 to 1,000 people these days. RStudio Conf, you know, much bigger. We're aiming for like 2,200 people maybe this year.

Much bigger. We've gone up to four tracks this year from three tracks in the past, kind of trying to keep it smaller and more focused. You know, it's more of an industry conference, like it's a little, I don't know, it's a little ritzier, like the food's a little better.

But I still think either conference, the best thing about these conferences still—this isn't going to be true forever, but it's still true right now—the vast majority of people attending useR or RStudio Conf are like the only person in their group or their company that's really excited about R. And so you go from being like, I'm this weirdo that really likes R and no one else likes it around me, to being surrounded by, you know, a thousand other weirdos just like you. And that is really, really fantastic and really, really fun in both conferences.

Yeah, that sense of belonging, very important.

Exactly, exactly.

And speaking of belonging and actually, you know, community, there's a question, great question from Desmond. I think you'll like this one because you're highly invested into equality and helping minority groups. So Desmond Choi asks: How can data scientists do pro bono work and give back to the community? Faced with unprecedented challenges such as climate change, fake news, growing income inequality, are there datasets which data scientists, both professional and amateurs, could data wrangle, do EDA, exploratory data analysis, and model to shed insights and contribute to solutions?

Yeah, there's a number of really fantastic organizations that can help you if you're interested in doing this. I know DataKind is one. I think it's Data for Good.

Yep.

There's another that basically kind of matches up data scientists who want to give back in some way with, you know, companies doing or organizations doing, you know, important work in the world who don't have, you know, the budgets to hire really expensive data scientists.

I think that's a really fantastic way to give back as a data scientist, is to, you know, find some organization, you know, maybe it's a local organization, maybe it's kind of smaller. I think that's awesome, just help people, help these smaller groups, these nonprofits, you know, NGOs, who have really important data and, you know, desperately need the help of data scientists.

But how do you even approach them? Do you send them an email saying, hey, I'm a data scientist, I'm willing to contribute, you know, three hours a week of my time? What kind of work can I do?

I mean, there's a couple of organizations where I kind of have semi-regular calls just to chat with their data scientists and kind of answer any questions that they have. I mean, that's how it worked for me. I'm not sure how that would generalize.

I think the other thing you have to accept is that in most of these cases you would be the first data scientist. And you know, the first data scientist generally can't do much data science. So you're not going to be deploying the latest in deep learning technology. Where you can really provide value is to take those 3,000 Excel spreadsheets they have and get it into one nice clean CSV file where you can start to turn data into insight.

But I think, you know, reaching out to organizations directly or, you know, connect up with DataKind or one of these bigger organizations that provide these matchmaking services, I think is a great way to get started.

And you yourself, you do quite a lot of work to help communities. I really liked what you said in one interview that there's a lot of underrepresented groups in data science and there is a way to help and help everybody feel comfortable in data science and pursue a career there. And one of the things you said was to build a nucleus of people who know each other and who can network and support each other. Tell us a bit about that and what has your experience been with specific maybe groups where you've helped, and have you seen this approach make an improvement?

Yeah, I mean, I don't know how much I have ever directly contributed to these things, but where possible, like where I'm seeing kind of groups of people starting to create some little nucleus, like anything I can do to help them, you know, I've tried to do.

I think one of the biggest successes in the R community—and, you know, I did very, very little to do with it—is like R-Ladies, because that's gone from a group of kind of like five women from various user groups to this kind of worldwide phenomenon that tens of thousands of people are participating in.

And I think that finding that core—there's a few people who can like, you know, starting anything new is tough, and having those people around you to keep cheering you on is so, so important.

And I think the other thing that the R-Ladies have done that has really contributed to their success is a sort of focus on process. Like, it's not just about, like, how do we do a good meetup? It's like, how do we help people create a new meetup that's going to be good?

Like, how do we create a meetup in a box for new meetup organizers? How can we give them some kind of process, some checklist to follow so that they can get started in a way that is most likely to lead to success? And I think that, to me, like thinking about process, thinking about workflow, that's something I think about in like every aspect of life.

Yeah, that's really cool. Speaking of R-Ladies, have you met Gabriela de Queiroz?

Yes, yes, yes.

She's really cool. She's been on the podcast twice now, and last time she was on, like, it's crazy. They've grown even between the two appearances on the podcast. I think they grew from something like 60 or 70 chapters to like 130 chapters around the world, and like from 30 or 20 countries to like over 40 countries.

They're making huge progress. It is very inspiring, as you say, to observe what impact they're having, and I guess you're right. It's like this model that they provide to people to create these meetups is the key.

Absolutely. The tools.

Okay, all right. Question. Oh, Desmond also had a bonus follow-up question. It's more of a technical one. What are your thoughts on useful but under-the-radar R functions and packages that you personally use quite a bit?

Again, I don't do that much in data analysis in R. I don't know. Like, I think one of my sort of favorite types of package now are these ggplot2 extensions.

You know, one that I've loved for a long time is ggrepel. Makes it really, really easy to automatically label points on a scatter plot without all the labels glomming on top of each other. Really, really useful package.

sf has really revolutionized plotting spatial data in R. Just makes it so much easier than it used to be. What's some other ggplot2 extension that I was using recently?

How does it feel that people are just developing these extensions for your original tool that you created a little bit back?

I mean, I find it mind-blowing. I mean, the other thing that just kind of blows my mind is there's now, like, RStudio offers this Tidyverse Trainer certification, and that just blows me away that not only are people learning and teaching my stuff, but now there's a mechanism by which you can be certified as a trainer. Yeah, just amazing.

Wow, that's really cool. Did they get your approval to do that certification?

Yeah, I mean, it's mostly happened without me, but I did look through the exams. And Greg Wilson, who was involved in Software Carpentry, was really instrumental in getting this set up as well.

I think it's a really great kind of combination of pedagogy, like how do you actually teach anything well? How do you teach programming well? Plus, you know, the basics of the stuff that I really believe in in the tidyverse.

Yeah, okay. Wow, very cool. That's a huge testament, once there's a certification for something that you've created. For sure, for sure.

Okay, thank you for those. So here's a couple career questions. So Alexander Perine or Alexander Perine, not sure how to pronounce this correctly. Sorry, Alex.

With data science being the current in-demand career path and all companies starting to employ data scientists, how does someone like myself that doesn't meet the required qualifications on a job posting combat and break into this field? And he specifies that most required qualifications that I've seen are asking for 10+ years of experience and want someone to know just about every program under the sun.

Yeah, I mean, I think the first thing to remember is that when you're looking at job ads, they often just have this laundry list of things that in an ideal world they'd love to have, and just because they ask for that and you don't have it shouldn't stop you from applying. But if you don't have the kind of experience or the credentials that they're looking for, you have to figure out how to sell your skills in some other way.

And I personally believe a really good way to do that is to think about building up a data science portfolio, like a website where you can kind of show off some of the projects you have tackled. And I think doing that, to sort of focus on not like, “Oh, I'm an amazing programmer,” or “I know all the latest and greatest deep learning techniques,” but focusing on like, “I'm a problem solver. Like, I can hit the ground running, I can work with your data in whatever crazy format it lives in, I can do some analysis, and then I can explain what I've done to people who are not experts.”

I think if you can build up that kind of portfolio through a combination of writing up case studies of things that, you know, maybe you can't share all the details, but you can share the broad outline, analyzing freely available datasets that you're interested in—these days, like the TidyTuesday project, that's a hashtag on Twitter, fantastic way of getting a bunch of little datasets. Just show that you can take some data and do something useful with it.

Like, that's what most companies want at the end of the day, is someone who can work with their data as it is and turn it into some useful insights for the company.

Yeah, I love that approach. That's something that I also recommend to students all the time: build a portfolio. And you don't even need to launch your own website, which will take you like half a day to put together, or you can even just put it on LinkedIn.

Like, I know plenty of data scientists who—and maybe that's even a better way because, you know, like Randy Lau, Kristen Kehrer, Kate Strachni, Favio Vazquez—plenty of data scientists who just post their work, not even like revolutionary packages they build. They just post what they're actually learning themselves, and they post it on LinkedIn, which has a blogging capability now, or on Medium, and then other people get to read it.

So not only can you show that off to employers, potential companies you want to work for, but other people get to read and other people get to learn. How great is that? Like, even if you don't get a job from it, you've helped like five people learn the language as well.

Absolutely. And even if no one or hardly anyone reads it, the act of writing up what you've done, you know, that helps you and improves your communication skills as well.

Totally agree. Yeah, really, really valuable. And just to add about what you said about the laundry list of qualifications, I would say that a lot of the time these employers unfortunately just don't know what they need because data science has only been around, what, like 10 years.

It's not accounting that's been around for hundreds of years, and it's very structured, and you know exactly: I need this accountant, I need a tax accountant, I need, you know, like an actuarial accountant or corporate accountant. Here it's like you're just shooting into the sky. So you might as well just write everything.

So yeah, approaching from that perspective, I agree with you. Just apply for the jobs anyway. Have that portfolio, build it up, and eventually you'll get something very, very good.

Okay, another career question from Elizabeth West. How will programming literacy shape the future of workforce?

Should everyone learn to code? How can we create pathways to efficiently translate across the space between those who code and those who don't? Interesting question, really touches on what we talked about already today.

Yeah, so I pretty strongly believe that not everyone's going to become a programmer, but I think everyone should be able to code because it just unlocks so much value. There's just so many of these little things in my own life that I kind of automate through code. I'm always doing little R scripts that kind of take data out of Google Sheets and do various things, or I could send a bunch of emails with code. It's just the ability to automate these kind of mundane life tasks I think is so valuable that everyone should learn it.

But wouldn't you say it's like asking for everyone to learn how to code is like asking everyone to learn how to dance? You know, maybe some people are just not inclined that way, and they might do it, but it'll be much harder for someone to learn to code than somebody else.

Yeah, and I think that's fine. I don't know, I think everyone should have the opportunity and be encouraged to learn how to program. If you don't like it, you're not forced to do it. But I do think it is something that's accessible to the vast majority of people.

You know, it's not this thing that can only be done by the intellectual titans. Like anyone can code. Not everyone is going to become a great programmer, but everyone can learn a few little useful things that'll, you know, solve some problem in their life.

And I think to me that's the key to teaching programming to a wider audience, is just focusing on what are some useful tools that I can give people? That it's not about data structures and algorithms and programming for the sake of programming, but what are some neat tools that I can give people? And I think data science is so great for that because everyone has some data that they're interested in, everyone has some website that they read all the time and they'd love to be able to scrape a bit of information off and aggregate it over time and see what's changing.

Mhm, okay. Okay, got you. Very interesting comment on that.

Okay, and so to finish off, let's talk a bit about some future-related questions. There's maybe three or four questions related to the future. You good to talk about predictions? Do you have a crystal ball, Hadley?

I do not, but I will try to give predictions that will not be famously wrong.

Okay, got you. So Morgan Mendes asks another question: What will be the most challenging aspect of learning data science in the future?

I mean, I think it's going to stay what it is today, which is wrangling crazy data formats into something that makes sense for you. I think that's always going to be hard.

Got you. Next question from Martin Chemka: Given the rise of fake news, deepfakes, and the reduction of trust in data science, will statistics be useless in the future and will we just rely on intuition or truthiness?

I don't think so. I mean, I think that statistics and data science and kind of thinking rationally, those are the key tools against the fight against fake news and meme things and listicles. It's hard, you know, the brain just has so many shortcuts. Your brain always wants to do the minimum amount of thinking to solve a problem, and I think statistics and data science, that's sort of part of training your brain to look a little deeper and to consider things a little more fully.

Mhm, mhm. But on the other hand, they're also the tool of the perpetrators, right? Like the statistics and data science and AI.

I mean, but this is like, you know, there's lies, damn lies, and then there's statistics. People have been saying this for, you know, the last 200 years. So I don't think that's anything new.

Okay, got you. Another one from Jennifer Cooper: One thing we should all be doing to make sure we are ready for the future of data science and machine learning? What is that one thing in your perspective?

I don't know. I'll give you two things.

Okay.

Learn to program and learn the idea of tidy data or normalized data. Like just learn how to collect data in a form that can be easily analyzed later on.

Fantastic. And there's another question here about the future from Ashish. It's how does the future look like for R? But we kind of already spoke about that in a way. So I'll rephrase that to what is the one thing that you're most excited for R in the coming future?

I mean, I'll tell you what I'm most excited about right now, which is in the very near future, which is we're currently working on a big release of dplyr. So you're going to be releasing dplyr version 1.0, hopefully in March. There's a lot of really cool stuff that's happened behind the scenes.

We've understood there's this kind of crazy idea that you can have a column of a data frame that is itself a data frame, which seems like a crazy idea and it kind of is, but it's sort of like a data structure. It's unlocked a bunch of potential in dplyr, making things a bunch more flexible so you can express kind of more ideas more succinctly with fewer functions.

I'm really excited about this release. It's going to be a big release. Hopefully gives you more power and it will be easier to use, easier to learn in the long run, which is kind of always the thing that makes me most excited.

Wow, that's really cool. This is a great spoiler. I think this podcast will come out just before that then. Awesome.

Okay, well, we're done with all the questions, and thanks for, you know, staying on the show for a bit longer than our usual hour. It's been really exciting.

Hadley, huge respect for everything you do, and there's plenty of fans in our network and I'm personally a fan. I have your ggplot2 book. I learned a lot from you. So please keep doing what you're doing. You're a great contributor to the community. Amazing, amazing work. Thank you so much for everything.

Thanks so much for having me.

And yeah, have a fantastic time in the US and speak to you some other time.

Yeah, thanks.

Thank you everybody for being part of our conversation today with Hadley. I hope you enjoyed it as much as I did and learned a lot of new things from Hadley.

My personal favorite was the way that Hadley actually thinks about the language and his advice about looking at things from a fresh perspective, like forgetting what you did in the past and looking with a new mindset at the same problems and coming up with different solutions. I think it's worked really well for him and we can see the results. They're impacting all of us, impacting the world. And that is something that we can all take away and apply in different areas of our careers and even lives.

And on that note, make sure to follow Hadley on social media. You can follow him on LinkedIn and Twitter. On Twitter he has almost 100,000 followers. By the time you're listening to this, it probably is 100. If it's not, let's push it to 100,000.

And of course, check out RStudio if you haven't yet. Hopefully you're inspired to check RStudio and some of the different packages Hadley is working on.

As usual, you can find all of the links and materials mentioned on the show in the show notes at superdatascience.com/337. There you will also find the full transcript for this episode.

And on that note, if you know somebody who is interested in RStudio, who's a fan of RStudio, who likes Hadley's work, who is following Hadley, then give them the gift of sending this podcast. Send them a link to this podcast so they can also listen and learn from Hadley. It's very easy to share. Just send them the link superdatascience.com/337.

And once again, thank you so much for being here today. I look forward to seeing you on the next episode and until then, happy analyzing.
