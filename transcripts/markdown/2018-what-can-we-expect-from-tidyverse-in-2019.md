# What can we expect from tidyverse in 2019?

The two most important things are, first of all, accept that you're going to get frustrated. And if you get frustrated and you have a hard time, don't blame yourself. It's not that you're stupid or it's not that you're not capable of programming. You're experiencing exactly the same thing that everyone experiences.

Welcome to the Data Science Conference, and today with us we have Hadley Wickham. He is our keynote speaker here, and he is working on tidyverse packages for R. So you are very popular in this community, but how would you describe your one typical working day?

So I think the way that I try and start every day is by writing. I'm normally working on a book or some other kind of big piece of writing. So the first thing I do after I get up and make a coffee is write for an hour or two, just because then even if you don't achieve anything else for the rest of the day, you've still put something in.

And I think that being able to spend some time writing is—it takes a long time to write a book, but if you spend an hour on it every day, you know, it's only a year or two years to write a book. So I think that that's really important to me.

And then the other thing that makes my day a little bit different is I only check email twice a day. So I use this tool called Batched Inbox, which means I only get emails in at 9:00 a.m. and 5:00 p.m. And that's just really nice because rather than having emails drip in all day and interrupt you, you just sit down and deal with 20 or 30 emails at once. It doesn't take you very long, it doesn't interrupt other stuff.

Yeah, great habits for, I guess, a productive day. And so you've been working on tidyverse for some time now, and what can we expect from it in 2019?

So one of the things we've been working on this year is—one of our goals is to not do any big new things, but just to make lots of little smaller things work together better. And so a lot of it, we call it spit and polish, just making things fit together, getting rid of lots of little bugs.

So I think next year we're going to tackle some kind of bigger things. I think two of them—the first one is this vctrs package, which I talked about in my keynote today. I don't think that's going to directly impact how data scientists use R, but it's going to help us again kind of write code that throughout the tidyverse is more consistent and easier to use, and we'll fix kind of a bunch of smaller bugs in dplyr and tidyr and purrr.

And then the other thing I've been thinking about more is sort of reproducible research and how can we make it easier to, you know, make sure your code is reproducible, and code that you wrote six months ago, how can you easily rerun that today even if a bunch of the packages that you use have changed? And so I really like this idea of kind of retrospective reproducibility.

So I think today you can do prospective reproducibility pretty easily. So if you decide from day one this is a really important project and you want to do it reproducibly, you can. But typically that's not how you discover you need to make your code reproducible. Typically it's you go back to code that you wrote six months ago and it doesn't work and you're like, “Oh, this is so frustrating. I know it's a package that's changed, but I don't know which one.”

So we're trying to think about how can we make it so that, how can we kind of automatically capture information so you can kind of roll back and say, “I want to roll back to where I was six months ago in terms of packages,” and have this code just—

Awesome. I also caught this part in your lecture where you were saying how some older packages or some other programming languages will have bugs that you don't really see if you don't know the theoretical side of things. So what would you say, should you first learn theory and then do practice, or should you first do practice and do theory, or are they both okay?

I think most people are better off learning the practical side of things first because it keeps you motivated. Like when you're learning R, I think the way you should start is by learning visualization because it's fun, you see something, you get this immediate payoff. Whereas if you start by learning the theory, most people don't find that very interesting and it's hard to keep your motivation up.

You know, there's certainly some weird people like me who really like to go into the theory, but I think that's the exception rather than the rule. So always better, whenever you're teaching, whenever you're learning, start off with practical things that keep you motivated, keep you digging into the details, and help you deal with all of the little frustrations you face along the way.

Great. So we can add here the question: your top tips for learning R and doing R for maybe beginners or maybe even advanced people.

So I think for learning R, or for learning anything really, the two most important things are, first of all, accept that you're going to get frustrated. And if you get frustrated and you have a hard time, don't blame yourself. It's not that you're stupid or it's not that you're not capable of programming. You're experiencing exactly the same thing that everyone experiences.

And you just have to accept that you're going to get frustrated, you accept you're going to be bad at it for a while, but you have to keep going anyway. And to do that, I think one of the most useful ways of doing that is to not learn by yourself, but find other people, find a community that you can learn along with.

So I think that, you know, maybe that's finding a local R meetup or an R-Ladies meetup if you're an R-Lady, and there's other things. There's a really neat R for Data Science online community organized around my *R for Data Science* book, which is just a really fun community that will kind of keep you motivated when you get stuck. You know, maybe no one else will know the answer, but at least they'll be like, “Hey, this happens to all of us, don't worry about it, keep on going.”

Yeah, great tips, thank you. And this is the question we had: is R merging with Python in the near future, or should we not expect that?

It's not going to merge. I think over time we're going to see the R and Python communities kind of collaborate more. So one of the recent projects that I've been involved with is this project called Ursa Labs, which Wes McKinney, the author of pandas, the very popular Python data manipulation library, is working on.

So Ursa Labs is hosted by RStudio. So we kind of provide the infrastructure, we're paying for Wes and some engineers. Hopefully there'll be other people contributing as well in the future. But you know, really what we care about as a company is, you know, we're called RStudio, we love R, we think it's awesome, but we also want to make it as easy as possible to interoperate with other communities like the Python community.

You know, there's thinking about how do you transfer data as easily as possible between different languages. That's Wes's current project, it's called Arrow. It's all about how do you store modern data science data in memory as efficiently as possible, and then how do you share that across programming languages.

And then we've got a bunch of other projects at RStudio, hopefully making it as easy as possible if you mostly use R but use a little bit of Python, to make that easier, and then our commercial products to make it easy to publish both R notebooks and Jupyter notebooks as well. So not merging, but definitely coming closer together.

Yeah, great. So do you have something to add maybe?

I think one other thing I'd like to talk about, because I just released this package and there'll be a blog post about it very soon, is a new package called conflicted. And the idea of the conflicted package—normally in R when you load two packages and both of those packages have a function with the same name, the last loaded package wins.

And that can be really confusing because sometimes when you update a package it adds a new function that overrides a function you previously used, and you don't get a nice error message, you get something really cryptic because now you're just giving completely the wrong thing to your new function. So the goal of the conflicted package is to make any conflicts like that, any ambiguity like that, an explicit error message to force you to resolve it.

And so it feels a little bit weird to me that sometimes the right thing is to loudly throw an error, but I think conflicted just solves this whole class of problems by making them explicit. So try out the package and stay tuned for the blog post in the near future.

Awesome. We can also link the blog post in the video, and thank you so much for the interview and thank you for coming to the conference.

Very welcome, thanks for having me.

Thank you.
