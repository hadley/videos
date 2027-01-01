# Advanced R: Q&A (advr06 16)

**Jon Harmon:** Welcome to the R4DS Online Learning Community's Advanced R Book Club. We're delighted to host Hadley Wickham today for a Q&A. Hadley's chief scientist at RStudio, soon to be Posit.

This is taking place right after this cohort finished the object-oriented programming section of the book, and the goal is to start there. I put in the chat your talk from rstudio::conf this summer about R7 because that's not in the book. That's the new object-oriented system, and I think we have some questions in here that relate to that.

## Moving the tidyverse from S3 to R7

**Jon Harmon:** About R7: R7 being the new successor to S3 and S4 that is currently in progress, there's a question for all of the S3 that's in the tidyverse. Will the goal be to update all of that to R7 or just as it comes up?

**Hadley:** I think at some point we will commit to switching it wholesale, but that will be some point in the probably fairly distant future because we want to do small experiments to make sure that R7 can do everything we need. But because R7 is perfectly backward compatible with S3, there's no reason for us to not do that, and I think that's the goal.

It does take a while. One of the things we'll have to figure out is if R7 goes into base R or features needed to make it work go into base R, how do we work that in the tidyverse when we need to support the last four versions of R? We've got some little challenges we'll need to face along the way, but confidently we can figure that out.

![Wickham appears on camera in front of a bookshelf while discussing support for multiple R versions.](images/00204.jpg)

## Why tidyverse functions become generics

**Jon Harmon:** June asked: There are a handful of functions in the tidyverse that are written as generics with only `data.frame` for the methods. I know `mutate` is like that. I'm not sure what else. What's the motivation behind that design? What are some pros and cons around that?

**Hadley:** I think the dplyr examples are good examples because the fact of that generic allows packages like dbplyr and dtplyr to work because you can now translate the expressions that you write into other systems, whether it's SQL or data.table or something else. I think that that's the big advantage of making things generic: other people can come along and implement the same method for other types of object or other approaches.

The big cost of making them generic is that it then becomes much, much harder to make changes to the original function. Sometimes we leave functions as regular functions for quite a long time until we're pretty confident that they're correct.

![Wickham speaks on camera; no code or slides are shown.](images/00291.jpg)

Things like `pivot_longer` and `pivot_wider` I think are not generics. There are functions in tidyr that are not generics yet because we're still incubating them and want to be pretty certain that we've got the right interface before we open them up for other people to extend.

## A possible third edition of Advanced R

**Jon Harmon:** That makes sense. I mentioned that the second edition of *Advanced R* came out, I think it was three years ago now. Do you have any plans for a third edition?

**Hadley:** Not currently. There will be one eventually, I'm sure. I guess *Advanced R* is missing something on R7. And then I think the way we think about tidy evaluation has evolved quite a bit since the book was written.

Everything in the book is still correct and true, but we've mostly come up with ways to avoid having to learn all of that theory in the vast majority of cases. That would be nice to update at some point too.

![Seated in front of the bookshelf, Wickham holds a hand near his chin.](images/00373.jpg)

**Jon Harmon:** Specifically, you probably don't know exactly: would R7 be a separate chapter, do you think, or largely replace?

**Hadley:** I guess it could be another chapter in the object-oriented system. I think it would probably become the first chapter, and then S3 and S4 would get much shorter. I don't know. I love all of my method dispatch diagrams for S4 with emojis, but I'm not sure how useful that is.

I think it mostly convinces you that multiple dispatch plus multiple inheritance is really complicated and that you shouldn't use it. And that once that's written, that probably doesn't deserve that much space in the book.

## Using S4, R6 and ggproto

**Jon Harmon:** On that note, Federica, who led this cohort and set this all up, she asks, what are the criteria? I know everything I can think of that you write is S3. Do you ever use the other object-oriented systems, and if so, when?

**Hadley:** I almost never use S4. The one place we do use it is in lubridate because we needed the double dispatch in order to do things correctly for date-times. I think lubridate is likely to be one of the places where we try out R7 first because that would allow us to eliminate that S4 code, which is a little trickier for folks to understand and to maintain.

![Wickham appears on camera as he explains why lubridate uses S4 and might try R7.](images/00479.jpg)

I use R6 a few places, mostly internally, like when we do need some kind of mutable object to track state over time, but I don't love exposing that to the user. Generally that gets somewhere in the depths of the package.

I think the scales package might use it because the scales package has to take every layer and every facet panel in ggplot2 and accumulate all of the ranges for all of the aesthetics. And doing that without having some object that gets modified, you have to pass some object all the way down deep into this function and then take all the results all the way back up again. Having a mutable object makes that so much easier. But from the outside, you don't know about that. You're never forced to confront that.

## Q&A

**Jon Harmon:** Makes sense. I guess to throw in, technically ggplot2 has its own system, right?

**Hadley:** Yes. But ggplot2 also has an object-oriented system embedded inside of it called ggproto, which only exists for bad reasons, I think. But it's too hard to get rid of it at this point. If you want to extend ggplot2, you will learn a little bit about ggproto.

Fortunately, it's very similar to R6, so there's not too much to learn. At various points we've considered rewriting it to use R6 instead, but it doesn't seem to be worth it.

## When to use object-oriented programming and the Tidyverse Design Guide

**Jon Harmon:** Makes sense. The next question is, are there any styles or roles of R users that you wish knew more about object-oriented programming? And are there any that you think really should learn more about object-oriented programming? One aspirational and one, no, seriously, this is when you need it.

![Jon, identified on screen as jonthegeek, wears headphones and an orange-and-blue bow tie. Bookshelves and artwork are behind him.](images/00629.jpg)

**Hadley:** I don't know. I've always had a problem trying to put into words why object-oriented programming is so useful. And it's not 100% clear to me that it's that useful during data analysis.

I think it's definitely something that, as you transition from being someone who uses R primarily for data analysis to doing more programming and software engineering, starts to become more important because it's an important tool in your toolbox for making code do different things in different situations and isolating things so that separate concerns are not mingled together and making it easier to maintain over time.

But it's hard for me to say when you should use it. I can look at packages and be like, oh, you should have used it then, or it would be much easier. But it's one of the things I still struggle with, is how to say when you should be thinking about it.

**Jon Harmon:** Fair.

**Hadley:** On that, once I'm done with all the books I'm currently working on, the next book I want to work on is this *Tidyverse Design Guide*. The title might change, but the idea is to start getting into those issues, like what sort of problems, like when you see this pattern, this is a good opportunity for you to use object-oriented programming. Or when you do this, you should be thinking about these three things. Or this sort of problem, here are the three approaches you might take and the various pros and cons.

Hopefully, that book's going to be two or three years of writing, but once that's done, we'll hopefully have some more, like at least case studies and examples of why use OO programming instead of something else.

**Jon Harmon:** That makes sense. And that tees up a question really well that I heard you were working on that next. Before then, would it be useful to you to get comments on what's there now, or is it so far from done that it wouldn't be very helpful yet? Because a lot of us are interested in reading it.

**Hadley:** It's so far from done, I think it's not that useful. Some of the chapters, you can see it's me dumping random sentences that's not understandable by anyone else, and some of them are a little more fleshed out. But I think generally it's just too—like, you'd be telling me things I already know and haven't had the time to do.

## Revisiting functionals, tidy evaluation and error messages in Advanced R

**Jon Harmon:** That is totally fair. I think that's all the object-oriented questions that we have right now. Diving into some more *Advanced R* topics: Is there a chapter in *Advanced R* that you wish you could have added but you didn't? Like it wasn't quite there, there wasn't enough to include it at the time, three years ago.

![Jon speaks from the same room, seated in front of bookshelves beneath a print of The Starry Night.](images/00824.jpg)

**Hadley:** I'm trying to remember something I did three years ago. I don't know. Looking at it now, it feels like there's stuff I would move out a bit more now than add.

**Jon Harmon:** Fair enough.

**Hadley:** I don't know. I've been working on purrr lately, and so it feels to me like that whole functionals chapter should be a purrr vignette. But I think that's a pretty natural kind of flow for us, like as things develop, stuff that was in the book originally moves into vignettes, and stuff that's in vignettes we decide is more generally applicable, and it flows from place to place over time.

**Jon Harmon:** That totally makes sense. Is there anything that you would really like to expand on, if not totally redo or add?

**Hadley:** I guess probably the tidy eval stuff. There's the tidy eval. I think we've learned quite a lot more about how to use conditions effectively in code now, in terms of stuff we're using more in dplyr and purrr and places, in terms of chaining error messages so you get enough context to figure out where problems come from.

For example, the next version of purrr, when a map function generates an error, it will automatically tell you which index, which element that error occurred on, which is really important. It's taken us a surprisingly long amount of time to figure out how to do that.

I looked: in plyr, which is one of the precursors to purrr, it was so close. There's this `.inform` argument that you could use which would do that for you, but it didn't do it for you automatically because it made it too slow. It turns out the reason it was slow was because we put the `tryCatch` inside the `for` loop instead of putting the `for` loop inside the `tryCatch`. It's like, I don't know, 10 years ago I was so close to it, but we missed it and it never came back.

**Jon Harmon:** That's funny. All right, I need to get my other window back up. There we go.

## Referring to existing and new columns in tidyr

**Jon Harmon:** This one I think relates to some recent changes in tidyselect. June is asking, how do you decide that an argument in data-wrangling functions should take a column as a string versus a symbol or both? The example he gives is `names_from` versus `names_to` in `pivot_wider`, but there are other examples.

**Hadley:** I think generally the convention we've gone with for tidyr is that if you're providing the name of an existing column, it should use tidyselect. That means when you're working with it interactively, you provide the bare column name. But that does support quoting the column name as well because that's useful for avoiding `R CMD check` notes.

![Hadley appears on camera wearing earbuds, with bookshelves and framed pictures behind him.](images/01066.jpg)

Then when you're providing the name of a variable, a column you're going to create, that should always be a string. But we can't fully realize that vision because that would require breaking a bunch of existing functions to make them stricter. We've opted to not do that. But the basic principle is if it's a new variable, it should be a string. If it's an existing variable, you should be able to refer to it any way that you can refer to a variable with tidyselect.

## Replacing purrr-style anonymous functions with base R syntax

**Jon Harmon:** That makes sense. Let's see. Another question that I think I have seen you speaking about recently. June asks, what is the future of purrr-style anonymous functions in the tidyverse for development, education, etc., given the new base R anonymous function shorthand?

**Hadley:** I think we've decided that they're dead to us. They'll continue to work where they work today. We won't add support for them in new places, and we will not use them in the documentation where possible.

![Hadley continues speaking from the same room, seated in front of the bookshelves.](images/01142.jpg)

It took us quite a while to figure out how to do this, but in the next version of purrr, the examples all use the base pipe and the new anonymous function syntax.

**Jon Harmon:** You support back before the base pipe still, right?

**Hadley:** Yeah, we've decided our best compromise is that the package itself will continue to work, but the examples will not. If you read the examples in an older version of R, it gives you a message saying the examples may use the base pipe and the new function syntax operator, which will not work in your version of R.

I think that we decided that's a reasonable compromise because I think in most cases people are not interactively using new versions of tidyverse packages on old versions of R because it's running in some development or production environment that's using an old version of R. Hopefully that will not cause problems. But we're doing that as an experiment in purrr, and if that experiment goes well, I think we'd roll that out to dplyr and everywhere eventually.

## Choosing tidy evaluation idioms

**Jon Harmon:** This one might be too big of a question. We'll see. This is from Pierre. He asks, when programming with the tidyverse, when should you use data masking, the embrace operator, tidy eval, indexing with a pronoun, etc.? How to decide when to use all the different idioms, I guess.

**Hadley:** I've been working on a new chapter in *R for Data Science* on this because I think it's simple enough now that it can be part of *R for Data Science*. It doesn't have to be anything more complicated. Because when you're writing functions for data analysis, like when you're looking at your data analysis, extracting out repeated code, all you need to know about is embracing. That's it.

![Wickham appears on camera in front of a bookshelf; no code is displayed.](images/01282.jpg)

All you need to know is how to recognize an argument is either data masking or tidy selection, which you can do by looking at the documentation. Then you have to embrace if you're using an argument that's going into one of those tidy eval arguments. That's pretty simple, I think.

The other cases that are more complicated are if you're starting to use it in a package, then you've got to consider how to suppress the false positives from `R CMD check`, where you've got to learn about `.data` or putting variable names in quotes. Or if you're iterating over variables somehow using `map` and not `across`, where you're probably going to have a character vector of variable names that you have to index into somehow. But I think both of those last two cases are relatively much less common. Embracing should get you 90% of what you need most of the time.

## Becoming a better programmer after Advanced R

**Jon Harmon:** Then the last one that's mostly *Advanced R* related. I think we asked this the last time we had you in this group: what would you recommend reading after *Advanced R* to become a better programmer? Trevin says that *Mastering Shiny* and *R Packages* are on his list. Are there any non-R books that you would recommend?

**Hadley:** Yeah, I think in other programming languages there is a much wider selection of books where you can learn to become a better programmer or a better software engineer.

But to benefit from them, you're going to have to learn another language generally. And you're going to have to figure out what bits of that language apply to R and which don't, which is a lot.

In some ways, it's not unreasonable to say at some point the next best thing you can do to become a better programmer in R is to become a better programmer in another language, because that's going to force you to learn a bunch of new things, expose yourself to a new community that does things slightly differently, expose you to ideas that maybe you don't see very often in R, either because they're hard to do in R or because maybe they're not popular. I think that is worthwhile.

In R itself, I don't know, it feels very self-serving to only recommend my own books, but I legitimately wrote those books because nothing else existed at the time that I really liked, and nothing still really does. There's bits and pieces here and there, but there's lots of stuff you can pick up from blogs, but I don't know of any big treatments that I particularly like. I think one of the Colins wrote *Efficient R Programming*. That's a good one. That's pretty good. But there's not that much, unfortunately.

The other bit of advice, which is basically useless, is to write a book about it, because that's a really good way of learning stuff. That's helped me become a better programmer, writing books about it, but I don't think that's terribly useful advice in general.

**Jon Harmon:** I will say on that, though, it's interesting to watch when you're working on a book, because I remember there was something in *Mastering Shiny*. Was it the whole thing around how modules are called? Something fundamentally changed while you were working on the book. And you could see comments going back and forth of refining how the code worked because it was hard to describe it. And that's a good sign that maybe something needs to be changed.

**Hadley:** Yeah, we did something to the modules, which was like turning them in, rather than changing the order, or turning them inside out somehow, that I think made a big difference. But writing about stuff doesn't have to be a book. Writing a blog post is super useful; forcing yourself to get concrete and explaining to someone else really exposes where you don't understand things.

I see someone mentioned SICP in the chat. Yeah, that was one of the books that I found really opened my mind to the possibilities of things. I think that was the book that made me realize, oh, I can implement my own object-oriented programming system. Whether that was a net good thing for the world, since I've now created like four different object-oriented programming systems in R, whether that's good or not is a different question.

But I think that really helps you think about the smallest possible components of a programming language and how you build them up into something big. But it is a pretty dense book.

**Jon Harmon:** Yeah, that's *Structure and Interpretation of Computer Programs*, second edition, for anyone who can't see the chat.

![Harmon, wearing headphones and an orange-and-blue bow tie, appears on camera. The book itself is not shown.](images/01685.jpg)

## Documenting the dots in ggplot2 layers

**Jon Harmon:** June asked a lot of questions. What is the future of documentation for ggplot2? Specifically, it's hard to know what can go in the dots of layers. What are the challenges of doing this right?

![Harmon appears on camera with bookshelves and a starry-night painting behind him; no documentation is displayed.](images/01699.jpg)

**Hadley:** I don't know. It's the fundamental challenge of documenting ggplot2, because you have all these small pieces and you can combine those pieces in lots of different ways. I think there's some relatively simple stuff we can do to make it clear where the `...` goes, what the parameters are. Some of that we could probably automate with code a bit more to at least list them out.

But I don't know, some of it's unfixable without fundamentally re-architecting ggplot2, which we have no plans to do in the short term.

## The future of R Markdown, Quarto and vignettes

**Jon Harmon:** Gus asked, with everyone jumping on the Quarto train, what are the plans for R Markdown? Will it be moved to a legacy product as Quarto matures?

**Hadley:** I think it'll stay as is. R Markdown is a relatively incredibly popular tool. It's never going to go away. But all of the new stuff will be in Quarto.

Much of R Markdown is Pandoc plus knitr, and Quarto is also Pandoc plus knitr plus a bunch of other things. There's also quite a lot of overlap between Quarto and R Markdown because they both use knitr for the actual evaluation of R code. It's not like everything is going away. It's just that what handles the Pandoc side of things is shifting to a new toolkit.

**Jon Harmon:** What would it take for vignettes to move to Quarto?

**Hadley:** CRAN has to install Quarto. And that's not something we have any control over. And not just CRAN, but saying CRAN has to install it makes it sound like it's one thing, but what I mean is all four or five people who actively maintain checks on CRAN would have to install it on their machines of varying architectures.

I don't think it's never, because the CRAN folks tend to be pretty big into reproducible documentation and literate programming. They jumped on R Markdown and Pandoc pretty quickly. I don't think it's never going to happen, but we're not going to make any big plans for it until that happens. Particularly since there's relatively few advantages of it for vignettes compared to R Markdown.

**Jon Harmon:** We have a question that I don't know that you would have a lot of insight on, but I think there's a related question. The question is, how would you look for jobs that use R? For example, for data science and analytics, which keywords or specialized job boards do you recommend? And on that same idea, do you have any tips for searching for R things? Because searching for the letter R doesn't work.

**Hadley:** I have literally no idea how to find a job because I've only had two real jobs, one of which is a university job, which is totally different to an industry job, and one of which was joining RStudio, which is different again. But I think, I don't know, searching for R, Google does in my experience seem to be fine by adding R onto things. If you Google for something with R and nothing relevant to R turns up, it's often because nothing relevant exists.

I don't know, I felt like that was a problem years ago, it was hard to find stuff, but now it's not something that I spend much time thinking about, which implies it works when I do it.

![Wickham appears on camera, seated in front of a bookshelf; no search results are shown.](images/01972.jpg)

## Finding intelligible examples of S3 and S4

**Jon Harmon:** Fair enough. Arthur asks, do you have any recommendations for where a newbie can find packages that demonstrate an effective and readily intelligible use of S3 or of S4?

![Harmon wears headphones and an orange-and-blue bow tie, seated in front of bookshelves and a Starry Night print.](images/01986.jpg)

**Hadley:** No. Part of the challenge is for S3 and S4 to be worthwhile, you have to be in a fairly complex scenario. Because if it was so simple you didn't need them, there wouldn't be any benefit to it. They're hard to find really simple examples because it doesn't make sense to use S3 or S4. In my opinion, you'll never find anything simple for S4 because it's fundamentally not simple.

S3, it's hard to find examples in the tidyverse because typically I think our most successful generics, the code ends up spread out over multiple packages because that's one of the benefits of S3: you can have different parts of the simple system implemented in different places. I'm sure there are good packages that illustrate the use of S3 in relatively simple cases, but I'm not familiar with them.

**Jon Harmon:** I can't think of any either because a lot of the places, like you say, when it's implemented, it's because something complicated is happening. And then you add on top of that things that are calling C code or something, and it makes it even more difficult to follow.

**Hadley:** The simpler packages in the tidyverse tend to be all around one type of data, like stringr for strings, lubridate for date-times. And there you don't need generics because everything's the same type.

lubridate has some now, stuff that I would consider to be mostly ill-advised, where most of the lubridate functions work on various different types of date-time data, so there's some generics there. All of the lubridate functions are generic because they can work with all these different types of date-time data. But I think now that was mostly a mistake and it's made things more complicated for relatively little gain.

## Where R could grow beyond Excel

**Jon Harmon:** Fair enough. We've got an anonymous question here. Where do you see R growing as far as sectors and applications?

**Hadley:** It's super popular in pharma. It's going to keep growing there, I would imagine. Seeing a lot like insurance and finance using it more and more. I hope that it keeps taking over mind share from Excel.

![Wickham appears on camera in front of a cubby bookshelf filled with books and colorful objects.](images/02178.jpg)

R isn't a good solution for everything you can do in Excel, but there's a lot of stuff that people have to do very painfully manually in Excel that they would have a much better time with in R. It's not a sector, but I think people who are doing quite sophisticated stuff in Excel would be much better served by learning R. It's going to be some initial pain and frustration, but they're going to end up with things that are so much more reproducible and so much easier to work with.

Think of the people—there's still hundreds of thousands of people collating, like, “Oh, we've got 12 monthly spreadsheets and I need to create a yearly spreadsheet,” and they're copying and pasting them all together, and no one enjoys doing that, and everyone knows it's error-prone, and they're looking for a better solution.

## Choosing what to work on next

**Jon Harmon:** Federica asked, with all the books you're working on and all the packages that you work on, how do you decide what's next?

**Hadley:** I don't know. That's a tough question. At the moment pretty much everything I'm working on is being driven by the second edition of *R for Data Science*. Writing out, re-looking at stuff and trying to explain things, it's forced me to reconsider so many little things here and there, and that's accumulated up into the bigger changes.

Otherwise it's, I don't know, somehow, I talk to a bunch of people, I'm on Twitter, and it somehow feeds into my brain, and I'm like, well, this feels like this is getting more and more important, and we're not putting any time into it, and maybe now is the time.

Another thing lately that we've been investing a lot in generally is error messages and input validation and making sure you get useful messages. It's not particularly sexy or exciting, but grinding down these edge cases so that when people do something really weird, instead of getting an utterly uninformative error three steps later, you get a nice error message that clearly says that the input type was not expected, and you get the name of the function where it occurs, ideally the argument, and you can easily get a traceback that takes you from exactly your code to where that happened.

It's not just about doing these big things. I think there's also a huge amount of value in the slow grinding down, this 1% improvement repeated again and again and again and again. Those things that'll save only a few seconds, but it'll save thousands of people a few seconds every several times a day. Hopefully, yeah.

Then generally I tend to flip between focusing on one or two really big things versus pushing out lots of smaller releases with minor changes, because after a while of working on one or two big things I start to get tired of that, or tired of all the design iteration, and I want to knock out a bunch of simple things. So I'll flip to that, and then after a while of that I get sick of doing all of these little incremental things and having to juggle six package releases at the same time, and I'm like, okay, I want to go back to focusing on one big thing for a few weeks.

![Wickham leans forward in front of the same bookshelf.](images/02425.jpg)

## Getting started with contributions and improving reprexes

**Jon Harmon:** Speaking of the little things, Gus asked, for those of us that would like to start contributing, how can we identify good first issues?

![Harmon sits with his arms crossed, wearing headphones and a bow tie.](images/02439.jpg)

**Hadley:** Yeah, that's a tough one. It's hard to contribute new code for obvious reasons. It's hard to contribute documentation because often you can't write good documentation until you understand something really well. And the reason that you want to contribute to the documentation is because the thing is poorly explained.

It's hard to write tests because figuring out the right kind of quantity and positive predictive value versus negative predictive value is tough. I think we've eliminated every obvious starting place. I think it's a matter of finding something small, whether it's in code or tests or documentation, working your way up.

Start by getting to grips with the whole GitHub pull request process by fixing some typos. There's tons of typos in the documentation; just find them and fix them. It's not a gigantic improvement, but you get that experience of doing the whole forking on GitHub, getting it on your computer, making a branch, pushing it together, doing the review. That kind of stuff is really useful.

**Jon Harmon:** That's funny. He says in the chat that he just found a broken link to fix, so he's going to get started on contributing right now.

**Hadley:** Yeah, and then once you've got that under your belt, another thing that's really useful is not necessarily fixing code, but read the issues that aren't tagged and help them make a better reprex.

So many of the issues, the first thing I have to do is turn whatever code they've provided, which is sometimes nightmarishly formatted—it's not in a Markdown code block—and get that into a correctly formatted Markdown code block and then style it. That's the first step. Anyone can do that. That is not something that I am uniquely qualified to do.

Then see if you can make the reprex any simpler, because that's the next thing I will do. And that is tough. Often, if you're more familiar with the actual implementation, I'll come into that with some idea of what the problem is and might be able to narrow it down. But you can still grind away at it.

I had a recent experience doing this because I have this problem in RStudio where I'm using the visual editor and I send a code block to the console and it's off by one line. No one else could reproduce this, and then we finally figured out it was some specific document that had this problem.

Then after multiple attempts, I discovered to trigger the problem, you have to have a code block and then somewhere below that code block, you have to have a bulleted list with at least two elements, each containing another code block. And then if you have that and then you delete a line somewhere higher up in the document, that triggers the bug.

I had some little hints of where that problem might have been coming from because one of the developers chimed in and talked about one of the problems, and that gave me the idea of my bulleted list. But that was a lot of trial and error and starting with, like, here is a chapter where this failed, and now I'm going to delete this half. Oh, it's gone, still there, so I'll try deleting that half. Oh, it's gone, so it must be this half.

And just iteratively grinding away, deleting one thing at a time until nothing remains. That can be really useful to do in the issues as well. And then sometimes that reveals the problem and a workaround, and that's super useful.

**Jon Harmon:** That's a really good tip, going through the issues and trying to make the existing issues better rather than either trying to fix them or trying to add more issues.

**Hadley:** If you're going to go fix them, that's the first thing you have to do anyway. So it's a useful first step no matter what.

## How lubridate and clock handle date-time arithmetic

**Jon Harmon:** That's great. Corey asked, does clock use the same S4 as lubridate, or is that a spot where they diverge?

**Hadley:** Yeah, clock does not use S4. The reason that we had to use it in lubridate was to make plus and minus work. I think Davis dodged the issue in clock by not providing add and subtract methods, but providing more specific stuff. At some point we're going to have to resolve this tension between lubridate and clock.

I think the way we're going to do that is that lubridate will use clock with some defaults set so that you get reasonably good behavior. One of the things that's both good and bad about clock is that if there's any chance of ambiguity arising, it forces you to confront it up front, even if it's only potential and not actual in your data. That requires you to learn a bunch more about datetimes than you probably want to. Probably good for you, but probably not necessarily what you want to be doing to solve a data analysis challenge.

![Wickham speaks from a room with bookshelves behind him; no code or examples are shown.](images/02798.jpg)

It turns out one of the drawbacks of `+` is there's no way to supply additional arguments to deal with all of these various ambiguities. I think what will probably happen is lubridate will keep using `+` behind the scenes that will call some clock functions with the right default arguments set. If you don't like them, then you can call the clock function yourself. We have a stringr, stringi situation going on.

## Debugging pipes one step at a time

**Jon Harmon:** Makes sense. We have an anonymous question: What is your typical approach to debugging pipes? Do you have a suggestion of where to learn pipe debugging?

![Harmon wears headphones and an orange-and-blue bow tie, with bookshelves and artwork behind him.](images/02852.jpg)

**Hadley:** I don't use that many pipes because I don't do that much data analysis. But generally, if I have a problem with a pipe, I break the pipe up and check it a step at a time to make sure it's doing what I expect. I think that's, I don't know, a sterling way to do it sometimes. If it's really long, that might be a sign it's too long; you should have broken it up earlier.

Otherwise, there's this general strategy of dividing something in half. Is this half okay? Is this half okay? Then you can quickly narrow down by splitting the problem in half each time to figure out what the root source of the problem is.

## Plans for the RStudio data browser and haven

**Jon Harmon:** That makes sense. Arthur asks, has Posit considered updating the data browser in RStudio? For wide data, it can be hard to inspect a given line, for example, no line highlighting, paging of columns.

![Harmon appears on camera; the data browser is not shown.](images/02914.jpg)

**Hadley:** I think that's something that's on the very long to-do list to re-examine at some point. No plans in the immediate future, but we definitely know that there are weaknesses and places we could do better. It's a matter of accumulating enough of those small data browser things that it's worth someone spending a couple of weeks on it, loading it all up in their head how it works, and then figuring out how to make it better. Some point in the future.

**Jon Harmon:** Arthur also asks, what future do you see for haven? Any plans to expand functionality, for example, show value labels in data browser, provide helper functions like labelled?

**Hadley:** Not really. I don't know, I think haven's basically done from my perspective. We'll keep maintaining it, keep updating it as ReadStat, the underlying package, changes, but I don't care enough about that as a problem to spend much more time on it. I think it's great that the labelled package exists and folks are using it and building on top of haven.

## When to automate software maintenance

**Jon Harmon:** Makes sense. Ethan says that the description of maintaining and fixing software sounds like it can be a lot of manual work. Is that ever frustrating when the end product often automates things?

**Hadley:** I don't know, I think it's something you have to live with. You either come to accept that or you leave software development as a field. I don't know, I'm mostly okay with that now.

Over time we automate more and more. I think usethis is a really good example of a package where we've spent some time to automate stuff. We generally do it too late. Typically when we automate something in usethis, we're like, oh wow, we should have automated that ages ago.

But I also think that that's the right approach because if you automate things too early, you spend all this time automating things and it would have taken you less time to do it by hand. That's an easy trap for programmers to fall into.

![Wickham speaks on camera in front of his bookshelves.](images/03066.jpg)

## Learning how an unfamiliar package works

**Jon Harmon:** Trevin asks, when looking at a new-to-you package, especially a bigger package, how do you go about learning how it works and understanding the code?

**Hadley:** I've been doing quite a lot of this lately because now our policy is, when we deliberately make a breaking change to a package, we will do pull requests to any package that we break on CRAN. We do this, I think, partly to build our own empathy with package developers, partly to help them out, and partly to expose ourselves to what packages look like.

My experience is I'm getting better and better at parachuting into a package that I've never used before. I've got no idea what it does, but I know this one test now fails that didn't fail, and I have to fix it. I guess my experience is more like I'm getting better at not understanding a package so I can just fix it.

I try and stay razor-focused. I'm not like, oh my God, this is awful. Why would anyone do this? This code is formatted the craziest way I've ever seen. I don't know, I have to stay focused on what is the one specific thing I want to fix.

Otherwise, when there's a package I really want to understand, I find the best way for me to do that is to rewrite it and tweak it and do things the way that I would do them, because that forces me to carefully work through what is this code doing? Why is it doing it this way?

Then most of the time I just leave that on my computer, and sometimes if I feel like it's a particularly useful contribution, I'll do a pull request back to the maintainer. But mostly that's the way I understand things, by implementing them myself and changing things and seeing what breaks.

**Jon Harmon:** I have done that same kind of thing, and I'm wondering, with you as a very experienced package developer, how often do you find, “Oh, that's why they did it that way,” after you've rewritten it and something breaks?

**Hadley:** Oh, sometimes. A lot of it I'm like, “Oh, that's why they did it this way, because this thing didn't work, because that thing didn't work, and this thing didn't work.” If they changed this one thing up here, all of this code goes away and it's not needed.

**Jon Harmon:** Fair enough.

**Hadley:** I think the biggest struggle I have is when I read code, I expect to have a fairly clear mental model of what are the types of all the things? Is this a vector? Is this a matrix? Is this a data frame? When I read code where I can't build that up because it's too wobbly, like you can feed it anything and it does something, it's hard for me to reason about and it's easy to build this tower of hacks.

You've got this very unstable foundation. Sometimes you can stabilize it all up and it all comes okay, and sometimes it gets worse and worse and more hacks on top of hacks on top of hacks. Particularly, I see this a lot with tidy evaluation, where it's very clear someone has iterated their way to a solution, and I'm like, “Okay, well, here's 30 lines of `!!` and `enquo` and `{{ }}`,” and I'm going to delete all of that and replace it with four characters because you're doing and undoing things repeatedly.

I understand people get to this state because they try things out and get things working and change them a little bit, but because I understand how it all works, I'm like, “Okay, just do this, it's very simple.”

**Jon Harmon:** And it turns out that they just need to pass the dots or something along those lines.

**Hadley:** Yeah, exactly.

![Harmon wears headphones and an orange-and-blue bow tie, seated in front of bookshelves and framed art.](images/03326.jpg)

## Making the office more comfortable

**Jon Harmon:** Trevin asked, and this is probably going to close it up, stealing this question from Chris Albon: What have you bought in the last few years that has made you a better programmer or has made programming more enjoyable?

**Hadley:** What have I bought?

**Jon Harmon:** Or I guess otherwise acquired.

**Hadley:** I think one thing I did relatively recently is I decided it was time to refresh my office. I got nice stands for my monitor and my laptop so they all float off the desk.

![Wickham sits in front of shelves filled with books and objects. The monitor and laptop stands he mentions are not visible.](images/03363.jpg)

There's more clear desk space, and they're all at the right height, and it's easy for me to move them up and down. That was a few hundred dollars' worth of bits and pieces, but I don't know how much of it's an improvement and how much of it's just a change, and that's all you need sometimes.

I also had my office chair professionally cleaned for the first time in, I don't know, eight years. I spend like eight hours a day sitting in this thing. I was like, “Oh, it's looking a little grimy, maybe I should have it cleaned.” That was quite nice too.

**Jon Harmon:** I think that is going to take us right to the time. Thank you very much. This video will be up on YouTube shortly, and we thank you a ton for joining us today.

**Hadley:** You're very welcome. Thanks for having me.

**Jon Harmon:** Bye, everyone.

**Hadley:** Bye.
