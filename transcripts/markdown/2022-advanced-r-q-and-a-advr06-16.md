# Advanced R: Q&A (advr06 16)

Welcome to the R-Ladies online learning community's Advanced R Book Club. For those of you watching on YouTube, the R-Ladies online learning community is a free and open community of R learners helping each other learn more about using R. We offer free R help on our Slack at rfordatascience.io/join, and we also host a number of book clubs like this one.

We're delighted to host Hadley Wickham today for a Q&A. Hadley's chief scientist at RStudio, soon to be Posit. He created the packages known as the tidyverse and wrote or co-wrote four R-related books so far.

*R for Data Science* with Garrett Grolemund, and for the upcoming second edition, Mine Çetinkaya-Rundel. That book inspired the creation of this community. He wrote *ggplot2: Elegant Graphics for Data Analysis*, which is being updated to a third edition right now with Danielle Navarro and Thomas Lin Pedersen. He has *R Packages* with a second edition that's currently in progress with Jenny Bryan. And this club, *Advanced R*, which had a second edition a few years ago now.

Today we're going to focus primarily on *Advanced R*, but feel free to also ask questions about Hadley's other books or other R-related topics, and we'll get to those if there's time. The link to ask questions is in the chat, and I'll repost that occasionally for anyone who joins later. So without further ado, welcome.

All right. So this is taking place right after this cohort finished the object-oriented programming section of the book, and so the goal is to start there. I put in the chat your talk from RStudio::conf this summer about R7 because that's not in the book. That's the new object-oriented system, and I just want that to be available so that everyone can be aware of that because I think we have some questions in here that relate to that. So I guess we can go ahead and get started.

Sounds good.

All right. So about R7: R7 being the new successor to S3 and S4 that is currently in progress, there's a question for all of the S3 that's in the tidyverse. Will the goal be to update all of that to R7 or just like as it comes up?

I think at some point we will commit to switching it wholesale, but that will be some point in the probably fairly distant future because we want to do kind of small experiments just to make sure that R7 can do everything we need. But because R7 is perfectly backward compatible with S3, there's no reason for us to not do that, and I think that's the goal.

It does take a while. One of the things we'll have to figure out is if R7 goes into base R or features needed to make it work go into base R, how do we work that in the tidyverse when we need to support the last four versions of R? So we've got some little challenges we'll need to face along the way, but confidently we can figure that out.

That makes sense. So we had a question. I'm sorry, I archived that one. I'm not sure who asked that one, but June asked: there are a handful of functions in the tidyverse that are written as generics with only `data.frame` for the methods. I know `mutate` is like that. I'm not sure what else. What's the motivation behind that design? What are some pros and cons around that?

I mean, I think the dplyr examples are really good examples because the fact of that generic allows packages like dbplyr and dtplyr to work because you can now translate the expressions that you write into other systems, whether it's SQL or data.table or something else. So I think that that's the big advantage of kind of making things generic, is that other people can come along and implement the same method for other types of object or other approaches.

The big cost of making them generic is that it then becomes much, much harder to make changes to the original function. And so sometimes we leave functions just as regular functions for quite a long time until we're pretty confident that they're correct.

So things like `pivot_longer` and `pivot_wider` I think are not generics. Well, there's functions in tidyr that are not generics yet just because we're still incubating them and want to be pretty certain that we've got the right interface before we open them up for other people to extend.

That makes sense. So I mentioned that the second edition of *Advanced R* came out, I think it was three years ago now. Do you have any plans for a third edition?

Not currently. There will be one eventually, I'm sure. I guess *Advanced R* is missing something on R7. And then I think the way we think about kind of tidy evaluation has evolved quite a bit since the book was written.

So everything in the book is still correct and true, but we've mostly come up with ways to avoid having to learn all of that theory in the vast majority of cases. So that would be nice to update at some point too.

And yeah, specifically, I mean, you probably don't know exactly: would R7 be a separate chapter, do you think, or largely replace?

Yeah, I guess it could be like another chapter in the object-oriented system. I think it would probably become like the first chapter, and then S3 and S4 would get much shorter. I don't know. Like I love all of my method dispatch diagrams for S4 with emojis, but I'm not sure how useful that actually is.

I think it mostly convinces you that multiple dispatch plus multiple inheritance is really complicated and that you shouldn't use it. And that once that's written, you know, that probably doesn't deserve that much space in the book.

On that note, Federica, who led this cohort and set this all up, she asks, what are the criteria, basically? I know everything I can think of that you write is S3. Do you ever use the other object-oriented systems, and if so, when?

I almost never use S4. The one place we do use it is in lubridate because we needed the double dispatch in order to do things correctly for date-times. And so I think lubridate is likely to be one of the places where we try out R7 first because that would allow us to eliminate that S4 code, which is a little trickier for folks to understand and to maintain.

I use R6 a few places, mostly internally, like when we do need some kind of mutable object to track state over time, but I just don't love exposing that to the user. So generally that gets somewhere in the depths of the package.

I think the scales package might use it because the scales package has to take every layer and every facet panel in ggplot2 and kind of accumulate all of the ranges for all of the aesthetics. And doing that without having some object that gets modified, you have to pass some object all the way down deep into this function and then take all the results all the way back up again. And so having a mutable object just makes that so much easier. But from the outside, you don't know about that. You're never forced to confront that.

Makes sense. I guess to throw in, technically ggplot has its own system, right?

Yes. But ggplot2 also has an object-oriented system embedded inside of it called ggproto, which only exists for basically bad reasons, I think. But it's too hard to get rid of it at this point. So if you want to extend ggplot2, you will learn a little bit about ggproto.

Fortunately, it's very, very similar to R6, so there's not too much to learn. But at various points we've considered rewriting it to use R6 instead, but it just doesn't seem to be worth it.

Makes sense. So the next question is, are there any styles or roles of R users that you wish knew more about object-oriented programming? And are there any that you just think really, really should learn more about object-oriented programming? So just kind of one aspirational and one, no seriously, this is when you need it.

I don't know. I've always had a problem trying to put into words why object-oriented programming is so useful. And it's not 100% clear to me that it's that useful during data analysis.

So I think it's definitely something that as you kind of transition from being someone who uses R primarily for data analysis to doing more programming and software engineering, then it starts to become more important because it's just an important tool in your toolbox for making code do different things in different situations and isolating things so that separate concerns are not mingled together and just making it easier to maintain over time.

But it's hard for me to say when you should use it. I can, you know, look at packages and be like, oh, you should have used it then, or it would be much easier. But it's one of the things I still kind of struggle with, is how to say when you should be thinking about it.

Fair.

So on that, once I'm done with all the books I'm currently working on, the next book I want to work on is this Tidyverse Design Guide. The title might change, but the idea is to start really getting into those issues, like what sort of problems, like when you see this pattern, this is a good opportunity for you to use object-oriented programming. Or when you do this, you should be thinking about these three things. Or this sort of problem, here are the three approaches you might take and the various pros and cons.

And so hopefully, that book's going to be two or three years of writing, but once that's done, we'll hopefully have some more, like at least case studies and examples of why use OO programming instead of something else.

That makes sense. And that tees up a question really well that I heard you were working on that next. Before then, would it be useful to you to get comments on what's there now, or is it so far from done that it wouldn't be very helpful yet? Because a lot of us are interested in reading it.

So it's so far from done, I think it's not that useful. I mean, some of the chapters, you can just see it's basically me dumping random sentences that's not understandable by anyone else, and some of them are a little more fleshed out. But I think generally it's just too—like, you'd just be telling me things I already know and just haven't had the time to do, basically.

That is totally fair. All right. I think that's all the object-oriented questions that we have right now. So diving into some more Advanced R topics: Is there a chapter in Advanced R that you wish you could have added but you didn't? Like it wasn't quite there, there wasn't enough to include it at the time, three years ago.

I'm trying to remember something I did three years ago. I don't know. Looking at it now, it feels like there's stuff I would move out a bit more now than add.

Fair enough.

I don't know. I've been working on purrr lately, and so it feels to me like that whole functionals chapter really should just be a purrr vignette. But I think that's a pretty natural kind of flow for us, like as things develop, stuff that was in the book originally moves into vignettes, and stuff that's in vignettes we decide is more generally applicable, and it kind of flows from place to place over time.

That totally makes sense. Is there anything that you would really like to expand on, if not totally redo or add, I mean?

I guess probably the tidy eval stuff. Yeah, there's the tidy eval. I think we've learned quite a lot more about how to use conditions effectively in code now, in terms of stuff we're using more in dplyr and purrr and places, in terms of chaining error messages so you get enough context to figure out where problems come from.

So for example, the next version of purrr, when a map function generates an error, it will automatically tell you which index, which element that error occurred on, which is really, really important. And it's taken us a surprisingly long amount of time to figure out how to do that.

And I actually looked: in plyr, which is kind of one of the precursors to purrr, it was so close. There's this `.inform` argument that you could use which would kind of do that for you, but it didn't do it for you automatically because it made it too slow. And it turns out the reason it was slow was just because we put the `tryCatch` inside the for loop instead of putting the for loop inside the `tryCatch`. So it's kind of like, I don't know, 10 years ago I was so close to it, but we just missed it and it never came back.

That's funny. All right, I need to get my other window back up. There we go.

So this one I think relates to some recent changes in tidyselect. June is asking, how do you decide that an argument in data-wrangling functions should take a column as a string versus a symbol or both? The example he gives is `names_from` versus `names_to` in `pivot_wider`, but there are other examples.

Yeah, so tidyr, I think generally the convention we've kind of gone with for tidyr is that if you're providing the name of an existing column, it should just use tidyselect. And so that means when you're working with it interactively, you just provide the bare column name. But that also does support quoting the column name as well because that's useful for avoiding `R CMD check` notes.

And then when you're providing the name of a variable, a column you're going to create, that should always be a string. But we can't really fully realize that vision because that would require breaking a bunch of existing functions to make them stricter. So we've opted to not do that. But yeah, the basic principle is if it's a new variable, it should be a string. If it's an existing variable, you should be able to refer to it any way that you can refer to a variable with tidyselect.

That makes sense. Let's see. So another question that I think I have seen you speaking about recently. June asks, what is the future of purrr-style anonymous functions in the tidyverse for development, education, etc., given the new base R anonymous function shorthand?

I think we've basically decided that they're dead to us. So they'll continue to work where they work today. We won't add support for them in new places, and we will not really use them in the documentation where possible.

It took us quite a while to figure out how to do this, but in the next version of purrr, the examples all use the base pipe and the new anonymous function syntax.

I mean, you support back before the base pipe still, right?

Yeah, so we've decided our best compromise is that the package itself will continue to work, but the examples will not. And so if you read the examples in an older version of R, it just gives you a message saying the examples may use the base pipe and the new function syntax operator, which will not work in your version of R.

And I think that we decided that's a reasonable compromise because I think in most cases people are not interactively using new versions of tidyverse packages on old versions of R because it's running in some development or production environment that's using an old version of R. So hopefully that will not cause problems. But we're just doing that as an experiment in purrr, and if that experiment goes well, I think we'd roll that out to dplyr and everywhere eventually.

Okay. This one might be too big of a question. We'll see. So this is from Pierre. He asks, when programming with the tidyverse, when should you use data masking, the embrace operator, tidy eval, indexing with a pronoun, etc.? So how to decide when to use all the different idioms, I guess.

So I've just been working on a new chapter in R for Data Science on this because I think it's actually simple enough now that it can be part of R for Data Science. It doesn't have to be anything more complicated. Because when you're just writing functions for data analysis, like when you're looking at your data analysis, extracting out repeated code, all you need to know about is embracing. And that's it.

So all you need to know is how to recognize an argument is either data masking or tidy selection, which you can do just by looking at the documentation. And then you just have to embrace if you're using an argument that's going into one of those tidy eval arguments. So that's pretty simple, I think.

And so the other cases that are more complicated are if you're starting to use it in a package, then you've got to consider how to suppress the false positives from `R CMD check`, where you've got to learn about `.data` or putting variable names in quotes. Or if you're iterating over variables somehow using `map` and not `across`, where you're probably going to have a character vector of variable names that you have to index into somehow. But I think both of those last two cases are relatively much less common. And so embracing should get you 90% of what you need most of the time.

Okay. And then the last one that's mostly Advanced R related. So, and I think we asked this the last time we had you in this group, what would you recommend reading after Advanced R to become a better programmer? Trevin says that Mastering Shiny and R Packages are on his list. Are there any non-R books that you would recommend?

Yeah. I mean, I think in other programming languages there are a much wider selection of books where you can learn to become a better programmer or a better software engineer.

But obviously, to benefit from them, you're going to have to learn another language generally. And you're going to have to figure out what bits of that language apply to R and which don't, which is a lot.

So in some ways, it's not unreasonable to say at some point the next best thing you can do to become a better programmer in R is to become a better programmer in another language, because that's going to force you to learn a bunch of new things, expose yourself to a new community that does things slightly differently, expose you to ideas that maybe you don't see very often in R, either because they're hard to do in R or because maybe they're just not popular. So I think that is worthwhile.

In R itself, I don't know, it feels very self-serving to only recommend my own books, but I legitimately wrote those books because nothing else existed at the time that I really liked, and nothing still really does. There's bits and pieces here and there, but there's lots of stuff you can pick up from blogs, but I don't know of any big treatments that I particularly like. There's certainly some other—I think one of the Colins wrote the *Fast R*, *Efficient R Programming*. That's a good one. That's pretty good. But yeah, there's just not that much, unfortunately.

I mean, other bit of advice, which is basically useless, is to write a book about it, because that's a really good way of learning stuff. That's helped me become a better programmer, is writing books about it, but I don't think that's terribly useful advice in general.

I will say on that, though, it's interesting to watch when you're working on a book, because I remember there was something in *Mastering Shiny*. Was it the whole thing around how modules are called? Something fundamentally changed while you were working on the book. And you could see comments going back and forth of refining how the code worked because it was hard to describe it. And that's a good sign that maybe something needs to be changed.

Yeah, we did something to the modules, which was just like turning them in, rather than just changing the order, or turning them inside out somehow, that I think made a big difference. But yeah, I mean, writing about stuff doesn't have to be a book. Writing a blog post is super useful; just forcing yourself to get concrete and explaining to someone else really exposes where you don't understand things.

I see someone mentioned SICP in the chat. Yeah, that was one of the books that I found really opened my mind to the possibilities of things. I think that was the book that made me realize, oh, I can implement my own object-oriented programming system. Whether that was a net good thing for the world, since I've now created like four different object-oriented programming systems in R, whether that's good or not is a different question.

But I think that really helps you think about the smallest possible components of a programming language and how you build them up into something big. But it is a pretty dense book.

Yeah, that's *Structure and Interpretation of Computer Programs*, second edition, for anyone who can't see the chat.

So June asked a lot of questions. What is the future of documentation for ggplot2? Specifically, it's hard to know what can go in the dots of layers. What are the challenges of doing this right?

Yeah, I don't know. It's sort of the fundamental challenge of documenting ggplot2, because you have all these small pieces and you can combine those pieces in lots of different ways. I think there's some relatively simple stuff we can do to just make it clear where the `...` goes, what the parameters are. Some of that we could probably automate with code a bit more to at least list them out.

But yeah, I don't know, some of it's just unfixable without fundamentally re-architecting ggplot2, which we have no plans to do in the short term.

All right. So Gus asked, with everyone jumping on the Quarto train, what are the plans for R Markdown? Will it be moved to a legacy product as Quarto matures?

Yeah, I think it'll basically kind of stay as is. R Markdown is a relatively incredibly popular tool. It's never going to go away. But all of the new stuff will be in Quarto.

And so much of R Markdown is kind of Pandoc plus knitr, and Quarto is also Pandoc plus knitr plus a bunch of other things. So there's also quite a lot of overlap between Quarto and R Markdown because they both use knitr for the actual evaluation of R code. It's not like everything is going away. It's just that what handles the Pandoc side of things is shifting to a new toolkit.

What would it take for vignettes to move to Quarto?

I mean, basically CRAN has to install Quarto. And that's not something we have any control over. And not just CRAN, but saying CRAN has to install it makes it sound like it's one thing, but what I actually mean is all four or five people who actively maintain checks on CRAN would have to install it on their machines of varying architectures.

So I don't think it's never, because the CRAN folks tend to be pretty big into reproducible documentation and literate programming. They jumped on R Markdown and Pandoc pretty quickly. So I don't think it's never going to happen, but we're not going to make any big plans for it until that happens. Particularly since there's relatively few advantages of it for vignettes compared to R Markdown.

So we have a question that I don't know that you would have a lot of insight on, but I think there's a related question. So the question is, how would you look for jobs that use R? For example, for data science and analytics, which keywords or specialized job boards do you recommend? And on that same idea, do you have any tips for just searching for R things? Because searching for the letter R doesn't work.

Yeah, I have literally no idea how to find a job because I've only had two real jobs, one of which is a university job, which is totally different to an industry job, and one of which was joining RStudio, which is different again. But I think, I don't know, searching for R, Google does in my experience seem to be kind of fine just by adding R onto things. If you Google for something with R and nothing relevant to R turns up, it's often because nothing relevant exists.

I don't know, I felt like that was a problem years ago, it was hard to find stuff, but now it's not something that I spend much time thinking about, which implies it just works when I do it.

Fair enough. So Arthur asks, do you have any recommendations for where a newbie can find packages that demonstrate an effective and readily intelligible use of S3 or of S4?

No. I mean, part of the challenge is for S3 and S4 to really be worthwhile, you have to be in a fairly complex scenario, right? Because if it was so simple you didn't need them, there wouldn't be any benefit to it. They're hard to find really simple examples because it doesn't make sense to use S3 or S4. In my opinion, you'll never find anything simple for S4 because it's just fundamentally not simple.

S3, it's hard to find examples in the tidyverse because typically I think our most successful kind of generics, the code ends up spread out over multiple packages because that's one of the benefits of S3: you can have different parts of the simple system implemented in different places. And I'm sure there are good packages that illustrate the use of S3 in relatively simple cases, but I'm just not familiar with them.

I can't think of any either because a lot of the places, like you say, when it's implemented, it's because something complicated is happening. And then you add on top of that things that are calling C code or something, and so it makes it even more difficult to follow.

Yeah, and then the simpler kind of packages in the tidyverse tend to be all around one type of data, like stringr for strings, lubridate for date-times. And there you don't really need generics because everything's the same type.

I mean, lubridate has some now, stuff that I would consider to be mostly ill-advised, where most of the lubridate functions work on various different types of date-time data, so there's some generics there. All of the lubridate functions are generic because they can work with all these different types of date-time data. But I think now that was mostly a mistake and it's just made things more complicated for relatively little gain.

Fair enough. We've got an anonymous question here. Where do you see R growing as far as sectors and applications?

It's super popular in pharma. It's going to keep growing there, I would imagine. Seeing a lot like insurance and finance using it more and more. I kind of hope that it keeps taking over mind share from Excel.

R isn't a good solution for everything you can do in Excel, but there's a lot of stuff that people have to do very painfully manually in Excel that they would just have a much better time with in R. So it's not really a sector, but I think people who are doing quite sophisticated stuff in Excel would be much better served by learning R. It's going to be some initial pain and frustration, but they're just going to end up with things that are so much more reproducible and so much easier to work with.

Think of the people—there's still hundreds of thousands of people collating, like, “Oh, we've got 12 monthly spreadsheets and I need to create a yearly spreadsheet,” and they're copying and pasting them all together, and no one enjoys doing that, and everyone knows it's error-prone, and they're just looking for a better solution.

All right. So Federica asked, with all the books you're working on and all the packages that you work on, how do you decide what's next?

Yeah, I don't know. That's a tough question. I mean, at the moment pretty much everything I'm working on is being driven by the second edition of *R for Data Science*. Writing out, re-looking at stuff and trying to explain things, it's just forced me to reconsider so many little things here and there, and that's kind of accumulated up into the bigger changes.

Otherwise it's just sort of, I don't know, somehow, you know, I talk to a bunch of people, I'm on Twitter, and it somehow feeds into my brain, and I'm like, well, this kind of feels like this is getting more and more important, and we're not putting any time into it, and maybe now is the time.

Another thing lately that we've just been investing a lot in generally is error messages and input validation and making sure you get useful messages. It's not particularly sexy or exciting, but just grinding down these edge cases so that when people do something really weird, instead of getting an utterly uninformative error three steps later, you get a nice error message that clearly says that the input type was not expected, and you get the name of the function where it occurs, ideally the argument, and you can easily get a traceback that takes you from exactly your code to where that happened.

So it's not just about doing these big things. I think there's also a huge amount of value in just the slow kind of grinding down, this 1% improvement repeated again and again and again and again. Those things that'll save only a few seconds, but it'll save thousands of people a few seconds every several times a day. Hopefully, yeah.

And then generally I tend to kind of flip between focusing on one or two really big things versus pushing out lots of smaller releases with minor changes, just because after a while of working on one or two big things I start to get kind of tired of that, or tired of all the design iteration, and I just want to knock out a bunch of simple things. So I'll flip to that, and then after a while of that I get sick of just doing all of these little incremental things and having to juggle six package releases at the same time, and like, okay, I want to go back to just focusing on one big thing for a few weeks.

Well, speaking of the little things, Gus asked, for those of us that would like to start contributing, how can we identify good first issues?

Yeah, that's a tough one. It's hard to contribute new code for obvious reasons. It's hard to contribute documentation because often, you know, you can't write good documentation until you understand something really well. And the reason that you want to contribute to the documentation is because the thing is poorly explained.

And it's hard to write tests because figuring out the right kind of quantity and positive predictive value versus negative predictive value is tough. So I think we've kind of eliminated every obvious starting place. I think it's a matter of finding something small, whether it's in code or tests or documentation, working your way up.

Start by getting to grips with the whole GitHub pull request process by fixing some typos. There's tons of typos in the documentation, just find them and fix them. And it's not a gigantic improvement, but you get that experience of doing the whole, you know, forking on GitHub, getting it on your computer, making a branch, pushing it together, doing the review. That kind of stuff is really useful.

That's funny. So he says in the chat that he actually just found a broken link to fix, so he's going to get started on contributing right now.

Yeah, and then once you've got that kind of under your belt, then you can start to look for—another thing that's really useful is not necessarily fixing code, but read the issues that aren't tagged and help them make a better reprex.

So many of the issues, the first thing I have to do is turn whatever code they've provided, which is sometimes nightmarishly formatted, it's not in a Markdown code block, and just get that into a correctly formatted Markdown code block and then basically style it. That's kind of the first step. And anyone can do that. That is not something that I am uniquely qualified to do.

And then see if you can make the reprex any simpler, because that's the next thing I will do. And that is tough. Often, if you're more familiar with the actual implementation, I'll come into that with some idea of what the problem is and might be able to narrow it down. But you can still just grind away at it.

I had a recent experience doing this because I have this problem in RStudio where I'm using the visual editor and I send a code block to the console and it's off by one line. And no one else could reproduce this, and then we finally figured out it was some specific document that had this problem.

And then after multiple attempts, I discovered to trigger the problem, you have to have a code block and then somewhere below that code block, you have to have a bulleted list with at least two elements, each containing another code block. And then if you have that and then you delete a line somewhere higher up in the document, then that triggers the bug.

And I had some little hints of where that problem might have been coming from because one of the developers chimed in and talked about one of the problems, and that gave me the idea of my bulleted list. But that was just a lot of trial and error and starting with, like, here is a chapter where this failed, and now I'm going to delete this half. Oh, it's gone, still there, so I'll try deleting that half. Oh, it's gone, so it must be this half.

And just iteratively grinding away, deleting one thing at a time until nothing remains. That can be really useful to do in the issues as well. And then sometimes that just reveals the problem and a workaround, and that's super useful.

That's a really good tip, going through the issues and trying to make the existing issues better rather than either trying to fix them or trying to add more issues.

Well, and then if you're going to go fix them, yeah, that's the first thing you have to do anyway. So it's a useful first step no matter what.

That's great. So Corey asked, does clock use the same S4 as lubridate, or is that a spot where they diverge?

Yeah, so clock does not use S4. And I think it avoids—the reason that we had to use it in lubridate was to make plus and minus work. And I think we kind of dodged the issue, Davis dodged the issue in clock by not providing add and subtract methods, but providing more specific stuff, which turns out to—I mean, at some point we're going to have to resolve this tension between lubridate and clock.

And I think the way we're going to do that is that lubridate will just use clock with some defaults set so that you get reasonably good behavior. One of the things that's both good and bad about clock is that if there's any chance of ambiguity arising, it forces you to confront it up front, even if it's only potential and not actual in your data. So that requires you to learn a bunch more about datetimes than you probably want to. Probably good for you, but probably not necessarily what you want to be doing to solve a data analysis challenge.

And it turns out one of the drawbacks of `+` is there's no way to supply additional arguments to deal with all of these various ambiguities. So I think what will probably happen is lubridate will keep using `+` behind the scenes that will call some clock functions with the right default arguments set. And if you don't like them, then you can call the clock function yourself. So we have kind of a stringr, stringi situation going on.

Makes sense. So we have an anonymous question: What is your typical approach to debugging pipes? And do you have a suggestion of where to learn pipe debugging?

I mean, I just don't really use that many pipes because I don't do that much data analysis. But generally, if I have a problem with a pipe, just break the pipe up and check it a step at a time to make sure it's doing what I expect. And I think that's, I don't know, a sterling way to do it sometimes. If it's really long, that might be a sign it's too long; you should have broken it up earlier.

Otherwise, there's this general strategy of dividing something in half. Is this half okay? Is this half okay? And then you can quickly narrow down by splitting the problem in half each time to figure out what the root source of the problem is.

That makes sense. Arthur asks, has Posit considered updating the data browser in RStudio? For wide data, it can be hard to inspect a given line, for example, no line highlighting, paging of columns.

Yeah, I think that's something that's kind of on the very long to-do list to re-examine at some point. So no plans in the immediate future, but we definitely know that there are weaknesses and places we could do better. It's just a matter of accumulating enough of those small data browser things that it's worth someone spending a couple of weeks on it, loading it all up in their head how it works, and then figuring out how to make it better. So, some point in the future.

Oh, Arthur also asks, what future do you see for haven? Any plans to expand functionality, for example, show value labels in data browser, provide helper functions like labelled?

Not really. I think it's like, I don't know, I think haven's basically done from my perspective. We'll keep maintaining it, keep updating it as ReadStat, the underlying package, changes, but I don't care enough about that as a problem to spend much more time on it. So I think it's great that the labelled package exists and folks are using it and building on top of haven.

Makes sense. Ethan says that the description of maintaining and fixing software sounds like it can be a lot of manual work. Is that ever frustrating when the end product often automates things?

I don't know, I think it's just something you have to live with. You either come to accept that or you leave software development as a field. So, I don't know, I'm mostly okay with that now.

Over time we automate more and more. I think usethis is a really good example of a package where we've spent some time to automate stuff. And we generally do it kind of too late. Typically when we automate something in usethis, we're like, oh wow, we should have automated that ages ago.

But I also think that that's kind of the right approach because if you automate things too early, you spend all this time automating things and it would have taken you less time to just do it by hand. And that's an easy trap for programmers to fall into.

So Trevin asks, when looking at a new-to-you package, especially a bigger package, how do you go about learning how it works and understanding the code?

Yeah, so I've been doing quite a lot of this lately because now our policy is, when we deliberately make a breaking change to a package, we will do pull requests to any package that we break on CRAN. And we do this, I think, partly to build our own empathy with package developers, partly to help them out, and partly just to expose ourselves to what packages look like.

So my experience is I'm getting better and better at parachuting into a package that I've never used before. I've got no idea what it does, but I know this one test now fails that didn't fail, and I have to fix it. So I guess my experience is more like I'm getting better at not understanding a package so I can just fix it.

And I just try and stay razor-focused. I'm not like, oh my God, this is awful. Why would anyone do this? This code is formatted the craziest way I've ever seen. I don't know, I have to just stay focused on what is the one specific thing I want to fix.

Otherwise, when there's a package I really want to understand, I find the best way for me to do that is to rewrite it and tweak it and do things the way that I would do them, because that forces me to carefully work through what is this code doing? Why is it doing it this way?

And then most of the time I just leave that on my computer, and sometimes if I feel like it's a particularly useful contribution, I'll do a pull request back to the maintainer. But mostly that's just the way I understand things, by implementing them myself and changing things and seeing what breaks.

So I have done that same kind of thing, and I'm wondering, with you as a very experienced package developer, how often do you find, oh, that's why they did it that way, after you've rewritten it and something breaks?

Oh, sometimes. A lot of it I'm like, oh, that's why they did it this way, because this thing didn't work, because that thing didn't work, and this thing didn't work. So if they just changed this one thing up here, all of this code just goes away and it's not needed.

Fair enough.

Yeah, I think the biggest struggle I have is when I read code, I expect to have a fairly clear mental model of what are the types of all the things? Is this a vector? Is this a matrix? Is this a data frame? And when I read code where I can't build that up because it's too wobbly, like you can kind of feed it anything and it does something, it's hard for me to reason about and it's easy to sort of build this tower of hacks.

You've got this very unstable foundation that people kind of, sometimes you can stabilize it all up and it all comes okay, and sometimes it just gets worse and worse and more hacks on top of hacks on top of hacks. Particularly, I see this a lot with tidy evaluation, where it's very clear someone has iterated their way to a solution, and I'm like, okay, well, here's 30 lines of `!!` and `enquo` and `{{ }}`, and I'm just going to delete all of that and replace it with four characters because you're just doing and undoing things repeatedly.

And I understand people get to this state because they just try things out and get things working and change them a little bit, but because I understand how it all works, I'm like, okay, just do this, it's very simple.

And it turns out that they just need to pass the dots or something along those lines.

Yeah, exactly.

Yeah. All right, so Trevin asked, and this is probably going to close it up, stealing this question from Chris Albon: What have you bought in the last few years that has made you a better programmer or has made programming more enjoyable?

What have I bought?

Or I guess otherwise acquired.

I think, I mean, one thing I did relatively recently is I just decided it was time to kind of refresh my office. So I got nice stands for my monitor and my laptop so they all just kind of float off the desk.

There's more clear desk space, and they're all at the right height, and it's easy for me to move them up and down. That was a few hundred dollars' worth of bits and pieces, but I don't know how much of it's an improvement and how much of it's just a change, and that's all you need sometimes.

I also had my office chair professionally cleaned for the first time in, I don't know, eight years. You know, I spend like eight hours a day sitting in this thing. I was like, “Oh, it's kind of looking a little grimy, maybe I should have it cleaned.” And that was quite nice too.

All right. Well, I think that is going to take us right to the time. So, thank you very much. This video will be up on YouTube shortly, and we thank you a ton for joining us today.

Yeah, you're very welcome. Thanks for having me.

Bye, everyone.

Bye.
