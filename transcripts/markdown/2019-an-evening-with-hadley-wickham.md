# An evening with

So there's a little bit of false advertising in my talk because I thought, like, you don't really want to hear me crank on about how amazing I am and all the greatest hits of the tidyverse for 45 minutes. So instead, what I'm going to do is talk about the biggest mistakes of the tidyverse. And I think this is actually really important because making mistakes is really important, and it's important to acknowledge them.

And I think a lot of people kind of think of really good developers—and I don't know, I feel like I can call myself a pretty good R developer now—like they think maybe the reason that I am different to you is that I make fewer mistakes. And that is absolutely not the case. I think the main difference is that I make more mistakes, but I make them as quickly as possible, and I learn from them, and I go on to the next thing as quickly as possible.

So one of the things that kind of guides my development practices is making mistakes as quickly as possible so hopefully you don't ever see them. But today I'm mostly going to talk about the mistakes that you have seen. So they'll loosely categorize into three categories.

Mistakes that had to be made: sometimes some of the mistakes I'm going to talk about, I think they're kind of unfortunate, but sometimes you've got to do something wrong before you can do it right. I'm also going to talk about mistakes that I now deeply regret but we're stuck with forever. And then there's a few other miscellaneous regrets.

And I've kind of loosely categorized them. We're going to talk about ggplot2 mistakes, dplyr mistakes, tidyr mistakes, and then a few miscellaneous tidyverse mistakes.

So let's dive in with ggplot2 and the greatest mistake, which is this line of code. Probably many of you have typed this line of code or something like it before and got this wonderful error message because ggplot2, of course, does not use the pipe but instead uses plus. So if we wanted to fix this, we've got to change that pipe symbol into a plus.

Now, the thing that is kind of most annoying about this mistake is this is a mistake that didn't actually need to happen. Did anyone here actually use ggplot? Okay, a couple of you. Before there was ggplot2, there was ggplot.

And I kind of brought this back to life a couple of years ago. I called it ggplot1. Obviously it was not called ggplot1 at the time, but you can still try it out today. I just brought it back to life and made it into a real package, and you can actually use it, and it works with the pipe.

Now there's some deep irony here that ggplot1 does not work with tibbles, for reasons I had no interest in discovering. But if you take the diamonds data set, turn it into a data frame, feed it into ggplot1, and call `ggpoint`—this is before there was `geom`, so you just said `gg` in the front—you can feed this all together with a pipe.

And so I actually talked about this. I dug out some of my old talks, so this is a slide about ggplot from 2006 where I talked about it being a functional grammar of graphics because the way it worked is that you composed things using functions. And I think that's a really cool idea and I still really strongly believe in that today, but I noticed at the time it doesn't lead to a particularly nice interface for creating a plot because you either have to save each thing and then modify it or you've got to wrap the functions inside of each other.

And if you've ever heard me talk about the pipe, this is basically the motivation for the pipe: to get away from this type of problem where you want to compose multiple function calls in a way that is easy to read and easy to write. So if I discovered the pipe or someone had discovered the pipe like 13 years ago, ggplot2 never would have existed. It just would have been ggplot the whole time.

So you can actually take this code I wrote in 2006 and you can update it to work today, and this code does actually work. So there's a few other mistakes I made here that did not make it into ggplot2, like this `ps`, which I'm reasonably certain stands for position scale. `gg` became `geom`, and this idea of not using—I think today I would put an underscore between the prefix and the rest of it to make it a little easier to read, but this is substantially similar to the ggplot2 code you might write today.

And unfortunately this is a mistake that, while I deeply regret it and in some sense never needed to be made, we can't get rid of it. If you want to learn the details of why, there's this RStudio Community thread, but basically, should ggplot2 use the pipe? I believe absolutely it should because it makes it consistent with the rest of the tidyverse. It brings it back to this idea that the one kind of interface you use for combining simple pieces is function composition. We don't use function composition in some places and addition in others. We use function composition everywhere.

Is it possible to rewrite ggplot2 so it would support both the plus and the pipe? I mean, anything's possible, particularly in R, but I think it would be so horrendously complicated and fragile that it's a bad idea.

Now of course we could just be like, well, let's give up on ggplot2 and let's make ggplot3—and I have been so tempted to do this—where the only difference between ggplot2 and ggplot3 would be that ggplot3 would use the pipe instead of plus. But I think the thing that really stopped me from doing this was Python 3, because there's been this massive kind of problem switching from Python 2 to Python 3 because it's in this awkward spot where it's not such a small change that you can do it without thinking about it, and it's not a big improvement, so you're like, “Oh, should I do this?”

So basically there's not going to be a ggplot3 that just uses the pipe. Maybe sometime in the future there will be another ggplot3, but to make that compelling, I think, to give people reasons to switch, it really has to do something special and not just be this one little change.

And no one has mentioned ggvis, which is another mistake, and declaring 2016 the year of ggvis was perhaps the biggest mistake I've ever made, and I have pledged to never ever declare anything to be the year of something unless I want to kill that technology.

But looking back at my slides, I think, just to pat myself on the shoulder a little bit, one thing I did really well even back in 2006 was think about how to market it. This was very obvious to me even 13 years ago: it doesn't matter how good your technology is if people do not know it exists. And I think thinking about marketing, like, there's a website—oh, and hey, ggplot is an unusual enough name that you can actually Google for it. And in the early days I actually had a Google Alert set up for ggplot, so anytime anyone on the internet mentioned ggplot, I was there, like either helping them out or just listening to their problems.

And I believe that today, and one of the other packages I've worked on relatively recently is pkgdown, which is basically a package for making websites for your packages. This makes it pretty easy to get a basic website up and running for your package. That today is table stakes.

If you want people to use your code, you have to tell them—they have to know that it exists and they have to know that it's going to help them. And spending your time not just thinking about the technical capabilities of your work, but how to tell other people about it, how to explain it, how to sell it, is really, really valuable.

Now the other mistake in ggplot that's unfixable is this unfortunate use of the dots as a separator in the argument name. So all of the function names use underscore to separate the words, but the argument names all use dots, which is unfortunate. But I think this kind of comes to this bigger question of, like, you want to be consistent, but what should you be consistent with?

And there's a lot of different options, and particularly for a tool like ggplot2, one thing that you might want to be consistent with is simply the past. Making small changes that, yes, improve things, but at this cost of breaking a lot of existing code, that's not always something that you want to do. But there are other things you might want to be consistent with. Do you want to be consistent with base R, if it is consistent for your use case? Do you want to be consistent with other R packages? And then the thing that we have been kind of thinking about the most recently is how can we at least be consistent within the tidyverse?

And one of the things I've been writing a little bit on lately is this tidyverse design principles site, which aims to kind of spell out, get some of the things that I know in my head out onto paper so A, I remember they exist, B, other people in my team know about them, and C, hopefully other people in the world can benefit from them as well.

Okay, so that was ggplot2. The biggest mistake is using `+` because, in some ways, I know that was a mistake that had to be made. If I did have a time machine, that would be the one thing I would use it for: I would go back in time 13 years ago and discover the pipe. And this idea of, like, we probably want to be consistent between the function names and the argument names, and I'd use underscores everywhere.

Now, what about dplyr? I think probably the thing I most regret is overriding `stats::filter`. Now, I still think, I understand why I made this mistake, because when you look at the help for `stats::filter`, you're like, “It applies linear filtering to a univariate time series or to each series separately of a multivariate time series.”

Now, I personally have never done linear filtering. I barely know what it is, and I was like, “This is such a good name, and it is used by such a lame function. I am going to take it.” But now I think that there are people who use this a lot. That's annoying, and particularly people in finance seem to use this.

I thought `filter` was a really good name at the time, but the other thing I've kind of realized more recently is it's not actually obvious when you're filtering: if you imagine a physical filter, is it the stuff that's caught by the filter or the stuff that passes through the filter?

Now, hopefully by telling you that metaphor I have not broken your understanding of `filter`, but I think now if I was to redo this, I would use a verb that more obviously conveyed that you were keeping these rows, rather than you're filtering them in, not filtering them out.

But again, I think this is a mistake we're stuck with. It certainly would be possible to change this. It would have to be a very long period of kind of deprecating `filter` so that every time you used it, it would tell you, “Stop using `filter`, it's going away.”

And my best judgment is at this point the people who actually want to use `stats::filter` now just call `stats::filter`, and so by attempting to undo that past mistake we would just make more pain for the world. Now, I certainly might be wrong, but that's why I'm not changing it.

Okay, this isn't a mistake, but this is going to lead up to this mistake: this idea of the rule of three. This is a kind of idea from programming: whenever you have copied and pasted something more than three times, you should think about how to turn it into a function, because that's going to extract out the duplication of your code. So when later on you've discovered you've made a mistake in your code, you don't have to painstakingly track down every single place you've copied and pasted your code and change it in exactly the same way everywhere.

But if you've tried to apply this rule with dplyr, you have probably hit this type of problem. So here I'm just going to naively turn this into a function. It's not a very good function for many reasons. It's very specific because you don't give it a data frame. You just give it—oh, oops. It's not very good. There was an incidental error. Okay, there we go.

It's not a very good function because it always computes the mean of a price variable, which is kind of—I mean, maybe this might make sense in the context of your data analysis, but this seems very specific. This is not something I'd ever put in a package because it's very tightly connected to a data analysis context. I think this might make sense in the context of a data analysis, but it still feels a little weird to me.

So it's a function that takes a data frame, the name of a variable. I take the data frame, group by that variable, summarize, computing the average price, and if I run this, I get this error saying that the column `var` is unknown. And that's because I've literally asked dplyr to group by the variable called `var`.

Right, this is the way that dplyr works: you say group by this variable that exists in my data frame, and here we have added this layer of indirection. I don't want to group by literally this variable called `var`. I want to group by the variable that is specified in this argument.

And so some people really object to this as a style of R programming. This is kind of like non-standard evaluation or tidy evaluation, and some people are like, “Well, that's just a bad idea.” If you really do not like this style of programming, you should just use Python, basically.

This is legitimately weird as far as programming languages go. This is one of the things that is weirdest about R in terms of it being a programming language, but I think it is one of the things that makes it particularly well suited for data science. And it's one of these properties that allows me to write packages like dbplyr and dtplyr, which allow you to write ordinary dplyr code like you already know how to do.

But dbplyr, for example, instead of executing your dplyr code, turns it into SQL. So you take `mtcars`, group it by cylinder, summarize it, computing the mean, and then arrange it in descending order, and dbplyr will generate the corresponding SQL for that.

And it can do that because of this idea of non-standard evaluation. It can take the things that you're doing kind of independently of what they actually do. It can take the kind of description of the action independent of the action and compute upon that in a lot of pretty cool ways.

And so dbplyr does that for databases, generating SQL. A newer dtplyr does the same thing, but allows you to use the fantastic data.table as your backend. So you write dplyr code and dtplyr translates that into the data.table code that is equivalent, but executes much, much faster.

So I think this property of R, this idea that you can refer to variables inside a data frame without having to constantly say data frame dollar sign variable, is really, really fundamental. But for a long time, solving this problem was really, really hard and required you to learn a bunch of theory.

Now, as of, I don't know, two months ago, you can just embrace the variable. So Jenny Bryan coined this term, which is obvious, but you put double braces around it, so you're embracing it. And what this tells `group_by` is that you've introduced this indirection. You don't want to group according to this variable called `var`. You want to group according to the variable that the user has supplied in this argument.

And so today, if you're trying to solve this problem, this is pretty much all you need to know for this simple case: just embrace it, put double pairs of braces around it. This is a special syntax that tells dplyr and other functions that use tidy evaluation to add this indirection: the thing is inside an argument, not directly. Yes, and we deliberately put spaces here just to emphasize that there is something odd going on.

But if you've learned about tidy evaluation, there's been a lot of wringing of hands. Actually, let me see if I can find this. Is tidy eval some destroying—there is actually a tidy eval destroying—let me see if I can find this. It's not easily searchable, but there was literally someone asked on RStudio Community, like, “Is this destroying everything?” So I'll research that the next time I give this talk.

So there's been kind of a lot of wringing of hands about how terrible and hard tidy evaluation is, and it was hard and it was terrible, but now it's pretty easy. And so what kind of led to that? What led to this mistake?

And I think basically this was my process of multiple false epiphanies, understanding how this process of non-standard evaluation or lazy evaluation or now tidy evaluation should work. So there are at least—I vaguely remember at least three false epiphanies that I've now forgotten, but at the point I was like, “Yes, I finally understand how it works, and the way I understood it before was totally wrong.” And that happened at least three times.

And then we got to lazyeval, which actually became a package. If you've ever used the functions with an underscore on the end, that's what lazyeval was. And then finally, working together with Lionel Henry, we actually managed to get a really solid theory to underpin this.

And I think the kind of mistake here was not the theory, because the theory I think is really cool and really amazing. It basically combines a couple of features of R, like this idea of first-class environments, this idea of non-standard evaluation, in ways that have not been done before in any programming language. I think the theory is amazing and beautiful and cool, and it allows me to reason about things that I could not before.

But by and large, like, no one else actually needs to care about that theory or wants to care about that theory. And so I think, unfortunately, we kind of pushed tidy eval out a little too early because I was so excited about it.

And this is one of the things that I kind of struggle with a bit over the course of my career: there are things that I think are so freaking cool and no one else does. And that’s fine. I spend eight hours a day programming R; that’s not what most normal people do. But sometimes it takes me a while to figure out, like, this is something that is a real game changer for you as a data scientist. It might take you a while to wrap your head around it, but then once you’ve got that, it’s really worth it.

And I guess I thought that was the case for tidy eval, that this is a really cool theory that everyone should know. I still believe it’s a really cool theory, but I no longer believe that everyone needs to know about it. And instead, our approach is now just to give a few little recipes that let you solve the most common problems. If you want to get beyond that, you’re going to have to grapple with the theory, but most of the time you’re not going to need to do that.

And so this was the theory that I was talking a little bit about. We had these, like, `enquo`, the bang-bang, a lot of new words, new terminology, quosures and enquosures and bang-bang and unquoting and quasiquoting. And that jargon is really important for precise technical communication, but it can also be extremely intimidating.

And I think one thing that I did not anticipate is just simply how many people find this kind of new syntax to be quite off-putting. Like, I read about crazy programming languages for fun, so I’m like, well, this is nothing. But when you’ve never seen it before, it’s basically ungoogleable. Right? You’ve got no idea how to pronounce that. You can’t Google for it. That’s a legitimate roadblock.

And I think one of the mistakes we made was pushing that before we had this better syntax. Now, obviously, this syntax isn’t that much better because you can’t Google for it. Although I love, like, embracing is such an evocative word for this, so hopefully you remember that.

The other mistake in dplyr, which I have legitimately no idea how it happened, is `recode()`. So this is what `mutate()` looks like. If you create a new variable in `mutate()`, you put the name on the left-hand side of the equals, which is basically what you do when you’re creating a new variable normally with the assignment operator. This works the same way with `rename()`. It works the same way in forcats with `fct_recode()`, but if you use dplyr `recode()`, it’s the opposite order.

And I have legitimately no idea why I thought this was a good idea at the time. And this appears to be, I think, the only—I forgot to check, but there were also some functions in plyr for this. Let’s see, replace—yeah, so I guess plyr did it in this way, where the old variable is on the left-hand side and the new variable is on the right-hand side.

So I think maybe my brain somehow regressed to plyr, which, seriously, someone had to point out to me. I think, what’s it called, there are a few functions in plyr that people still use, like `revalue()`, which is the same basic idea. Yeah, old and then new. So somehow my brain regressed back into this crazy bad syntax. That’s probably fixable just because we’ll kill `recode()` and replace it with something else.

Okay, so that was dplyr: biggest mistakes, conflicting with the existing functions `filter()` and, to a lesser extent, `lag()`, and then tidy evaluation, pushing it too soon, and `recode()`, I have literally no idea.

So what about tidyr? Well, I think tidyr, most of the time I love it, but a lot of tweets about, like, can you remember how `gather()` and `spread()` work? And it used to be really obvious to me which direction `spread()` and `gather()` worked in. And then Jenny Bryan explained this complicated metaphor using toothpaste, and it broke the connection in my head, so now I look them up and I’m like, I don’t know, I just try them randomly until one works.

And so it’s sort of interesting. I think this is kind of the new functions coming to tidyr very soon. It’s sort of on its way to CRAN in the next week or two, called `pivot_longer()` and `pivot_wider()`. But I think this is sort of the path of progress: it doesn’t proceed linearly upwards. Sometimes you make a mistake and you regress a little bit.

And this is something I’ve been working on for a scary amount of time, probably like 15 years. That’s deeply scary to me. You know, it started with reshape, and then we had reshape2, and then tidyr with `spread()` and `gather()`. I think actually most people found `melt()` and `dcast()` easier to use.

I am now fairly confident that `pivot_longer()` and `pivot_wider()`—first of all, it is obvious which one makes your data longer and which one makes your data wider. And again, in retrospect it just seems so freaking obvious: why not make the function that makes your data longer, like, let’s give it a name that puts “longer” in it?

And I did actually do a little survey just to kind of check: are these names that make sense? Is it just me that calls that longer and wider? And it turned out that the majority of people seemed like these are the verbs that are most evocative of these actions for most people.

So I do think here that these are mistakes that kind of had to be made. Sometimes you’ve just got to do things the wrong way and discover that it does not work. And this is hard for me because I write these functions and in that moment in time I know everything about them and they just seem so obvious to me. And it’s not until six months later that I’m like, oh, I’ve forgotten how they work, and then I read the documentation and it doesn’t really help, and I’m like, oh, maybe this wasn’t so good.

So I’ve kind of thought, like, maybe I should write them and then roofie myself and then try them the next day, but not to that point yet.

The other thing that struck me when I was working on `pivot_longer()` and `pivot_wider()` is that I went back, I was like, well, I’m going to have to explain to people how they should use these functions. And obviously I must have done that in the documentation for `gather()` and `spread()`. And that was clearly not the case because the documentation sucked, and I have literally no idea how anyone ever figured out how to use these functions.

So `pivot_longer()` and `pivot_wider()`, they have a much more memorable API. They do a bunch of new features, some inspired by data.table’s cast functions, some inspired by the cdata package. They do a bunch more. They’re much easier to remember and they have much better documentation. There’s now a massive vignette that explains pretty much every case you’re likely to encounter in the wild.

Now, of course, you never know, in six months’ time I’ll be like, oh well, `pivot_longer()` and `pivot_wider()` are shit, don’t use them. But I’m pretty confident these seem to work, and I have started collecting tweets where people say nice things about them to reinforce my biases.

Another thing that tidyr I think was a little sloppy with was, like, when do you need to put quote marks around a variable name and when don’t you? Now we’re moving to this pretty consistent standard: whenever you’re referring to an existing variable, you don’t need to put quote marks around it. When you’re creating a new variable, you do. And this lines up with the theory that underpins tidy evaluation and hopefully makes things a little easier to remember in the long run.

Okay, so I’m going through this pretty quickly, so there’ll be plenty of time for questions. Tidyverse miscellaneous regrets. The first miscellaneous regret is that I denied the power of factors for too long.

For a very long time, I guess up to three years ago, I basically believed that you never really needed to use factors, like that’s just this sort of artifact from modeling, where they’re really important in models because if you’re going to make a prediction, you can only make predictions about things that you’ve seen before. And so this idea of a factor where you have a fixed and known set of possible values is really, really important, but I thought otherwise you just do that when you’re modeling.

I don’t really frankly care that much about modeling, and so I just ignored them. But that unfortunately is not very compelling, while it worked for me because I basically don’t have to do real data analysis anymore.

I just do data analysis for fun, and when it stops being fun, it's easy for me to just stop doing the data analysis. So I think Jenny Bryan really persuaded me that factors are actually really important, because when you want to display a character variable on a plot in non-alphabetical order, you need to use a factor.

And so it's kind of funny because once I accepted that, it really felt like the functions just sort of started pouring out of me. There are a lot of functions on here, like, I don't know, 20 or 30 functions. It just felt like, oh, there's actually all of these functions that I've really wanted for a long time, but I didn't really realize it.

Some of them just give you kind of additional safety. When you're working with factors or you're working with levels directly in R, it's very easy to accidentally remove levels or overwrite them. Some of them just kind of give you protection.

Some of them give you things that are very hard to do otherwise, like this `fct_reorder2` works like `fct_reorder` or `reorder` in base R. You give it a variable, and hopefully I can remember how this works. You give it the factor you want to change the order of, and you give it an x and a y variable. And what it basically does is it makes sure the colors on your lines line up with the legend. So you can see that the lines are basically sorted by color.

And this is, I think, a surprisingly effective technique when you have a bunch of data, just sorting whether it's the x-axis or the factor levels. It can make a big difference in how easy it is to comprehend the plot. And so just having a function to do that really makes life a lot easier.

And then my last kind of regret is a little bit about the name of the tidyverse. I have a lot of positive feelings about the name the tidyverse because what came before it, which I can still barely bear to say because of the overweening arrogance of it, is the Hadleyverse. I could not talk about the body of work as the Hadleyverse. Other people called it that; I never called it that.

And I think just giving it a name was actually surprisingly powerful because it made me start thinking not just about individual packages, but this collection of work: how should the packages work together, and what things are missing, like forcats, for example.

But I think the downside of the name is that people think of it kind of like this enclosed universe that is somehow, despite being written in R, disjoint from R. You either use base R or you use the tidyverse. You have to be a tidyverse user or you have to be a base R user. There are these sort of two disjoint sets of code and, to a lesser extent, of people.

And that's totally not true because the tidyverse is R. And you can start out wherever you are today and write a little bit more tidyverse code. And that is fine. You do not have to sacrifice your life on the altar of tidy; you don't have to be Marie Kondo, you don't have to throw everything out and start from scratch. You can just use a little bit more, and it's fine to mingle tidyverse idioms with other idioms.

And I do not believe that most data analyses can be accomplished by the tidyverse alone. There's never been the intent to be everything. The intent is to be like, here's this kind of home base of things that work really well together. You'll use them a lot in a lot of analyses.

They share a lot of deep ideas, this idea of tidy data. The interfaces are constructed in such a way that hopefully when you learn one function, one package in the tidyverse, it makes learning the next package a little bit easier. But there's no intent that that's the be-all and end-all of everything. That's just a place to start.

And I think particularly—I’m biased, but I pretty strongly believe that's a really good place to start learning R because of this consistency. Doing data science is hard enough as it is. You don't want to have to be forced to memorize a bunch of special cases because this function behaves one way and this function behaves another way.

You want to start somewhere, and I really like this: there's this metaphor from Mark Guzdial, who's a computer science educator, of you kind of want this environment that's like Disneyland. It's kind of more real than reality in some sense, but it's safe and fun. And you can kind of start there in this really supportive environment that's designed to be easy to learn and easy to remember, and all the pieces fit together as much as possible, as smoothly as possible, and then you can learn the other stuff.

So I think one of my regrets is that idea, calling it this sort of—it's not a universe. It's not complete. It's not sufficient. It's just this part of R.

And I think the other thing is that I've read a few tweets recently about people being so surprised that they can use data.table and parts of the tidyverse together, which to me, it never occurred to me that that's something that you would think you couldn't do, because they're all just R packages. Lots of people use data.table and ggplot2 together. There's no reason you can't do that. If you don't like some part of the tidyverse, use another package.

I don't care. It doesn't hurt my feelings. I want you to be successful, however you're being successful. If the tidyverse is helping you do that, then obviously that's great and I love to hear that, but it doesn't matter. However you are being successful in R or doing data science in general, that's what makes me happy.

So to kind of sum up the greatest mistakes of the tidyverse—and maybe during the question period you can suggest other greatest mistakes that I've forgotten about. ggplot2: not discovering the pipe so many years ago meant that we have this kind of fracture where ggplot2 composes pieces using the plus symbol. Every other part of the tidyverse combines pieces using the pipe.

Also a few other little mistakes in ggplot2, like not using underscores to separate argument names, which I think I did because I wanted to be consistent with base. At the time, I think the thing that I remember is just having `na_rm` seemed so unnatural to me, because you type `na.rm` in every single other function in R, and that just seemed like a step too far at the time.

And I think now it's just easy to remember every word is separated by an underscore, regardless of whether it's in a function name or an argument name. Unfortunately it can't be in a package name for other reasons, but that kind of internal consistency, where you can learn this principle and apply it in lots and lots of different places, is really important.

So dplyr: again, I think I regret `filter` because it conflicted with the existing base `filter` function and because, in retrospect, it's not obvious what you're—are you filtering, are you keeping things in or are you filtering out? And then tidy evaluation was pushed a little bit early because I was so excited about the theory and no one else in the world was. Well, there's like five other people who are legitimately really excited about it. The `recode` function.

tidyr: a few mistakes were made in `spread` and `gather`, hard for people to remember. Hopefully those are now remedied in the new `pivot_longer` and `pivot_wider` functions. Also a little bit sloppy about when you needed to quote variable names versus leaving them unquoted. Now whenever you are creating a new variable you must put quotes around it because it does not exist somewhere that you can kind of refer to it.

Tidyverse generally: I regret denying the power of factors, and this one thing I do not like about the name, which I do like in so many other ways. And I think there was a surprising amount of brainstorming to come up with tidyverse. There was the dapperverse and the sveltverse, and we considered a lot of variations before we came up with the tidyverse, which I love as a name. And I love that it's not the Hadleyverse because it's not just about me; it's about the hundreds of other people who have contributed.

But I regret the fact that some people have taken that to mean that it's this isolated thing by itself. It's not. It's part of R. There's no expectation that it's the only thing you use, but hopefully it's a thing that helps you out. The goal is to help you out in many of your data analyses.

If you don't use it, I don't care. I'm happy either way, but I am obviously more happy if I can help you. Thank you.
