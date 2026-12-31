# State of the Tidyverse

## The state of the tidyverse

I wanted to talk not about visualization, unfortunately, but about the tidyverse generally. I wanted to give you an update on where things are going in the tidyverse, where we are today, talk about tidy eval, which I know has caused some unhappiness in various places in the R community, and then talk about what we're doing to address some of those problems in the future.

![The agenda lists the current state of the tidyverse, a tidy eval post-mortem, and lifecycle updates.](images/00025.jpg)

Talk outline

I made a few plots to show how things are going. The first one is the cumulative number of our package downloads: 2018 on the left, 2019 on the right. This data is not super trustworthy. I would love to believe that three quarters of a million people decided to use the tidyverse, I guess, on my birthday. But I think the main takeaway here is that the numbers are continuing to grow.

![By year-end 2018, ggplot2 leads dplyr, but in 2019 dplyr finishes ahead. Tidyverse has fewer downloads in both years.](images/00051.jpg)

Download trends for three packages

![A circle highlights a near-vertical increase of roughly three-quarters of a million downloads in the 2018 tidyverse line.](images/00073.jpg)

An abrupt jump in tidyverse downloads

It continues to amaze me how many people find these tools useful. The other thing that I think is fascinating is that 2019 was the first year that more people downloaded dplyr than ggplot2. I don't know what that means, but I think that's interesting.

Who works on these packages? My team at RStudio encompasses a bunch of people: Jim Hester, Thomas Lin Pedersen, Gábor Csárdi, Romain François, Jenny Bryan, Max Kuhn, Lionel Henry, me, Mara Averick, and Davis Vaughan. Very soon we'll be joined by Julia Silge on Monday.

![The portrait collage is now unobstructed, with an additional portrait at the right.](images/00115.jpg)

RStudio team portraits.

But as well as us, there's also a huge number of people in the community who contribute to the tidyverse. Last year, in fact, we had 236 unique contributors, which is so amazing and feels so wonderful to me. I also made this chart of the number of unique contributors comparing 2018 to last year.

![A dense list of contributor usernames fills the slide, illustrating the size of the community.](images/00127.jpg)

Tidyverse community contributors.

![Both lines rise throughout the year, ending at about 170 contributors in 2018 and 245 in 2019. The 2019 line has prominent jumps early in the year and around July.](images/00140.jpg)

Cumulative unique contributors in 2018 and 2019.

We ended up with quite a few more unique contributors last year because of two main events. These are the tidyverse developer days, which we did for the first time last year, but we're going to be continuing to do them a lot in the future. These happen after rstudio::conf, after useR!. That's a chance to get a bunch of people interested in the tidyverse or contributing to the tidyverse in a room with helpers, and we do a bunch of PRs to fix a bunch of issues.

## Highlights of 2019

You might also notice that there was a big jump in May of 2018. I did a little investigation to figure out what this was. This was me going into a PR-closing, merging frenzy in ggplot2. There were a lot of PRs that had been sitting there, so we got about 20 new contributors in one day because I merged all those PRs.

![The slide lists citation("tidyverse"), double braces, vctrs, vroom, and tidymodels.](images/00201.jpg)

Tidyverse highlights of 2019.

A few highlights of this year, I think. I'm excited that we now have a paper that you can cite if you want to cite the entire tidyverse, which you can get by using the `citation()` function. The idea of that paper is that rather than having to cite every package you might use individually, there's one place you can cite. It's a published article in the *Journal of Open Source Software*.

I have to admit that I'm slightly addicted to checking the citation count. Normally when you check the citation count of a paper, it changes maybe once every six months or something, but we've already had 17 citations in the two months it's been published, which is amazing.

Also, we introduced embracing, the double curly braces. I'll talk about that a little bit later, but it's part of our efforts to make tidy evaluation easier and more approachable so you don't have to learn about all the theory in order to use it.

The vctrs package is a bit of a mystifying package in some ways because if vctrs is successful in its goals, you will never know that it exists. The goal of vctrs is to make things work more consistently behind the scenes so that when you use a function in one package, your predictions about functions in other packages are more likely to be correct. That's the main impact for data scientists.

If you're a developer as well, it makes it much easier to create new types of S3 vectors. If you have a new type of thing, something that makes sense as a column in a data frame, vctrs provides a nice set of tools for this. If you want to learn more about this, you can check out, when it comes out, Jesse Sadler's nice talk about how you can create new types of vectors using this package.

Another cool package, which I think reflects some development processes, some coding practices that we'll see more of in the future, is the vroom package. vroom is a fast way of getting data off disk from CSV files or TSV files or whatever into R.

I think there are two things that are particularly interesting about it. The first is that it makes heavy use of C++11 behind the scenes. This is our first major use of C++11 in the tidyverse because we've been a little bit worried about whether enough people can use C++11, even though it is nine years after 2011.

But the main advantage there is it gives us easy access to multithreaded computation. vroom will use many, if not all, of the cores available in your computer to speed up data ingest.

The other thing that's interesting about vroom is it makes extensive use of this new technology in base R called ALTREP, which allows us to lazily load the data in the file. If you're working with a very large data set, vroom is only going to read in the data that you touch. If you read in a 10 GB file but you only look at one column or a small set of rows, it's only going to read that data up into memory, which of course makes things much faster and saves memory.

Last but certainly not least, I think another big thing that's been happening this year is Max and Davis have been working on tidymodels, a collection of packages to bring modeling into the tidyverse. I think that's coming up to speed this year with Julia joining that team. People are already using tidymodels effectively, but I think in the next year that's going to become a killer set of tools.

## Plans for 2020

A few things to look forward to that I'm excited about for 2020. I don't want to make any predictions that turn out to be famously wrong. I will not be declaring that 2020 is the year of anything unless I want to kill that thing.

![The slide lists dplyr 1.0.0, more problem-oriented documentation, less purrr, and googlesheets4.](images/00437.jpg)

Things to look forward to in 2020.

But a few things that I'm excited about. We've been putting a bunch of work into dplyr 1.0. This is one of the first times we've done a full-court press. There's been four or five people from my team working on this in various ways.

Completely new implementation, which makes it much easier to add new features. It's going to provide a solid base for future extensions. Also working on adding more problem-oriented documentation. I think we've always had pretty good or decent tutorials and reference implementation. We're also working now on more documentation that helps you solve specific problems.

We're also going to see less purrr, I think. If you're teaching an intro data science course, you will teach purrr much later as we provide tools to eliminate the use of purrr for some of the most important uses. vroom, for example, allows you to slurp up an entire directory of CSV files in a single call. tidyr has new functions for rectangling complicated or deeply nested JSON data. And dplyr is going to be bringing back the `rowwise()` verb.

There should be many fewer times that you need to use purrr when you're doing data science. I still strongly believe in purrr and functional programming as a programming toolkit, but you won't be forced to learn it just to do data science.

I'm also excited about googlesheets4. We've got some great ideas, I think, for making that even more flexible. Jenny is working hard on that. And I am personally hopeful that Google Sheets will be our primary data source for rstudio::conf next year, which will avoid a bunch of problems that we had this year with keeping data synchronized in various places.

## Tidy evaluation post-mortem

What I did want to talk about, though, is tidy evaluation because I think we did make some mistakes. Here's a provocative question that someone asked a little while ago: Will tidy eval kill the tidyverse? I'm pretty confident the answer is no.

![An RStudio Community post asks, “Will tidyeval kill the tidyverse?” The question is enlarged diagonally across the slide.](images/00586.jpg)

A provocative community question.

![An R function uses group_by(!!enquo(var)) to group by a supplied variable, then calculates mean price. The example calls it on diamonds using cut; no result is shown.](images/00592.jpg)

Tidy evaluation in a function.

But if you haven't seen tidy evaluation before, one of the challenges of programming with functions from dplyr and ggplot2, for example, is introducing indirection. In dplyr and ggplot2, normally you provide the name of the variable directly. But what do you do if you want the user to supply the name of the variable in a function?

Previously we had this technique where you did bang bang `enquo`. Bang bang `enquo` required that you learned about the theory of quasiquotation, and `enquo` made you think about these complicated things called closures. Now we have a system called embracing, which should allow you to solve the vast majority of problems along with a few other techniques, which means that you don't have to learn the theory if you don't want to.

![The mean_price function uses group_by({{ var }}) and summarises mean price. An example calls it on diamonds with cut as the grouping variable; no result is shown.](images/00633.jpg)

Embracing a function argument in dplyr.

We've also been working on lots of articles to explain this. I think I have these up again at the end if you want to grab them. But I wanted to talk about the mistakes we made.

![Three full URLs are visible: http://dplyr.tidyverse.org/dev/articles/programming.html, http://ggplot2.tidyverse.org/dev/articles/ggplot2-in-packages.html, and http://mastering-shiny.org/action-tidy.html.](images/00654.jpg)

Documentation links for dplyr, ggplot2 and Shiny.

I think the first mistake we made is that this problem as a whole was much, much harder than we thought. I know there've been at least five points where I'm like, yes, we finally understand how all of this should work. And at every point I was wrong, except for today, and I'm reasonably confident, more confident than I've ever been before, because we've been doing a much better job, I think, of creating this problem-oriented documentation, and we can see in that that we can solve the problems that most people are having.

![The slide lists three mistakes: underestimating the problem and producing too many partial solutions, overemphasizing theory with little benefit for data scientists, and introducing too much new vocabulary.](images/00666.jpg)

The speaker introduces a slide on mistakes.

I think the next mistake we made is the theory is beautiful and elegant. It is, I think, pretty much unique amongst programming languages because very few programming languages have the combination of first-class environments and computing on the language. I think it's really cool, and Lionel, who's worked on this a lot with me, thinks it's really cool, but most other people do not think it's really cool.

I think it's still worth it if you want to learn about the theory because you want to learn more about how these things work, but generally, if you're a data scientist trying to solve some problem, the cost-benefit for spending the time to learn the theory wasn't there. I think we also ended up introducing too much. We wanted to be precise, and so we ended up creating a lot of vocabulary that ended up overwhelming people.

I think two of our takeaway messages with this: I think one, being aware of the problem, is important, so that we are now more aware that there are things that we get excited about that are really exciting to us, but we know the rest of the R community are not going to be very excited about them. We're going to try and make it more clear what is the status of various things that we're working on. Is this something that we think is really cool but it's pretty experimental, maybe it's going to change radically? Or is this something that we now have grave doubts about and maybe it's on its way out in the future?

![The slide calls for better ways to get feedback without exposing ideas to everyone, and clearer indications of what is experimental.](images/00770.jpg)

Two takeaways for future development.

And think about how can we get feedback on ideas that need more feedback without forcing everyone to have to think about those issues. One of the ways we're doing that is trying to be more clear about where functions live in the lifecycle of a function.

## The lifecycle of a function

What is the lifecycle of a function? The place where most functions live is this stable lifecycle. We're pretty confident this is a function, it does what it says on the can, it's useful, we don't think it's going to change majorly.

![A spotlight highlights stable in a flowchart. Experimental functions can become stable; arrows also connect stable to questioning, superseded, and deprecated.](images/00825.jpg)

The stable stage of a function’s lifecycle.

Some functions, when we introduce them, we're like, seems like a good idea. I think when we first started introducing the pipe, I was like, this seems like a really cool idea, but no one's going to understand how it works. And it turns out that doesn't matter. The pipe is useful because it does something. It allows you to write code in a clear way. It doesn't matter if you don't understand how it works. You can still use it.

Sometimes we think we have a really good idea, and then later on we're like, maybe that wasn't such a good idea. We're starting to label those functions now with questioning when we're not sure if those functions are a good idea or not. Sometimes we'll think about it more and they'll end up back in stable. Other times it'll be like, oh, okay, we've finally figured out a better way to implement this function or a better way to solve this problem, and those functions become superseded.

![The spotlight moves to questioning. Arrows show that a questioning function can return to stable or become superseded.](images/00870.jpg)

The questioning stage of the lifecycle.

To give you an example of this, in dplyr 1.0, there were two functions, `rowwise()` and `do()`, that a lot of people really liked that we've had in questioning for a while. We figured out `rowwise()` can go back to being stable. I figured out why I didn't like it and fixed that problem, so it's stable again. `do()`, we've figured out a better way of solving it, so that becomes superseded.

Superseded functions I'll talk about a little more shortly. These are functions we don't think are the best solution anymore, but they're not going away. We've got a better approach, but you don't need to worry if you're using these functions that we're going to yank the rug out from under you. When we want to be clear that a function is going away, we'll tell you it's deprecated, and then when eventually it gets removed altogether, it becomes defunct.

![The slide contrasts functions on their way out with those retained despite a better alternative. It lists dplyr::tbl_df() and dplyr::do() as deprecated examples, and spread() and gather() as superseded examples.](images/00945.jpg)

Deprecated and superseded functions compared.

To contrast deprecated and superseded a little more clearly, a deprecated function is clearly on its way out in the near future, which probably means in the next year or two. You'll be warned when you use it. Whenever you use a deprecated function, you will get a warning. Currently you get that warning once per session.

![The deprecated column says users are warned and that removal is expected in less than two years. A presenter inset covers part of the superseded column.](images/00966.jpg)

Deprecation warnings and removal timeline.

I think maybe that's not warning you quite enough. We don't want to warn you every time you use it because if we warn you every time you use it, it's as annoying as taking the function away in the first place. We're still working on trying to get that balance right. How do we gently nudge you that maybe you should be moving away from this function without getting in your face all the time?

Two examples of that: the `tibble::df` function in dplyr, which was one way you used to create tibbles before we called them tibbles, is on its way out. Another function is `dplyr::do()`.

Generally, unless it's a very niche function, it will not go from stable to deprecated immediately. Normally it will go through a questioning phase first to make sure you've got plenty of notice if we're uncertain about something.

To contrast this, we're talking about the superseded lifecycle. We've also called this retired in the past. My thinking was, when you retire, you're not actively working anymore, but you're still a productive member of society. But when people heard that a function was retired, they're like, oh, they're going to take it out back and shoot it in the head.

We're changing the name to superseded to make it clear that we think there's a better alternative, an alternative that's maybe easier to use or faster or easier to learn or more powerful or something. We think you should learn that new approach when you've got some free time.

These superseded functions, they're not going anywhere. They're going to hang around for a long time, but they're not going to get any new features and they'll only receive really critical bug fixes.

![The slide says superseded functions remain available but receive only critical bug fixes, and suggests learning the alternative when time permits.](images/01072.jpg)

Maintenance of superseded functions.

A really good example of this: `spread()` and `gather()` and reshape in tidyr. They've been around for a long time. Hundreds of thousands of people rely on them. We think we've got a better approach with `pivot_longer()` and `pivot_wider()`, an approach that hopefully you can remember how to use, but `spread()` and `gather()` are not going away.

They will probably eventually go away, but in the case of `spread()` and `gather()` it's probably at least five years away. We do encourage you to switch. We will change them in our documentation, in our books, so that we don't teach them, we don't advise them, but those functions will live on for a long time.

On the other end of the spectrum, we've got these experimental functions. These are functions that we have played around with internally and we think they're interesting or cool, but we're not 100% sure about them. Maybe they'll go away, maybe they'll stay, we don't know.

![A slide says experimental functions need feedback, may or may not remain, and should be avoided in critical code.](images/01119.jpg)

The experimental lifecycle label.

We want you, if you are adventurous, to try these functions out and tell us: Do you love this function? Do you hate this function? What's going on? We can use that to inform our decisions. But don't use them in critical code. They may get removed in the future. Don't rely on them 100%. But if they are useful to a lot of people, we'll keep them around and hopefully remove that experimental label.

![A double-headed arrow spans “Building a stable foundation” on the left and “Getting it right” on the right.](images/01166.jpg)

Balancing stability and design.

All of this is in service of this tension: we want to give you a stable foundation that you can build upon and rely upon, but at the same time, because design is fundamentally iterative, we know we can't get it right the first time. Sometimes we want to be able to have a go at it a few times before we are confident. We want to make it clear where functions are on this so we can continue to build this stable foundation while trying to get it right in the long term.

To finish up, I think the big messages here: tidyverse seems to be doing pretty well. Lots more contributors. Really excited about how the community is contributing to the tidyverse. We messed up with tidy eval, but I think we've learned from it. One of those things that we've learned is that making it more clear what the lifecycle is will hopefully make it easier for other people to know what's going on. Thank you.

![Beside the speaker, a slide highlights growing tidyverse contributions, lessons learned from tidy eval, and lifecycle badges to guide function use.](images/01208.jpg)

The talk’s closing messages.

**Moderator:** Thanks, Hadley. We have time for a couple of questions, but if yours don't get asked, I'm sure Hadley's really easy to find and has free time to ask him afterwards.

## Q&A

**Audience:** Is vroom eventually replacing readr?

**Hadley:** Yes, vroom will not replace readr so much as readr will use vroom under the hood. In the long run you will use readr and it'll use the fast vroom code. That should hopefully happen in the next year.

**Audience:** Why less purrr? It's awesome.

**Hadley:** This is a statement. Yes, purrr absolutely is awesome, but I think one thing we see when teaching newcomers to data science is that there are a few things that you want to be able to deal with, like that you've got a directory full of CSV files. That is such a common problem. It's really nice to be able to deal with that before teaching about functions or functional programming or iteration.

For the most important tools, I think having some higher-level way to express what you want is a little bit easier. It's not about not teaching purrr. It's about teaching purrr later in the curriculum. Still really powerful. I still love purrr. It's not going away, but we're not forcing quite as many people to use it.

**Moderator:** Will there be a tidyverse solution to interactive web graphics, ggplot3?

**Hadley:** Thomas and I are arguing about that already, so maybe. Interactive graphics is still something that's very near and dear to my heart. I think we now understand some of the data structures, understand how we could fix some of the mistakes in ggplot2, but it still doesn't feel to me like the bottleneck, the critical problem that we need to solve next, but hopefully in the long term.

**Moderator:** Then the last one I think we have time for is: Will vroom be faster than `fread()` in data.table?

**Hadley:** Vroom is already faster than data.table in some circumstances because it's fast because it's lazy. It doesn't do as much work as data.table's `fread()` if you don't have to work with all of the data in the data set. If you go to the vroom website, Jim Hester, who's the author of vroom, put together a bunch of benchmarks. You can see where it does better than `fread()`, where it does worse than `fread()`.

**Moderator:** Thank you so much, Hadley.

**Hadley:** Thank you.
