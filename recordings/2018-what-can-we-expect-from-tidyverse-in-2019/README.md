# What can we expect from tidyverse in 2019?

## A typical day of writing and batched email

**Interviewer:** Welcome to the Data Science Conference, and today with us we have Hadley Wickham. He is our keynote speaker here, and he is working on tidyverse packages for R. You are very popular in this community, but how would you describe your one typical working day?

![The interviewer holds a microphone and faces Wickham, seated opposite her against a backdrop of sponsor logos.](images/00037.jpg)

The interviewer introduces Hadley Wickham.

**Hadley:** I think the way that I try and start every day is by writing. I'm normally working on a book or some other kind of big piece of writing. The first thing I do after I get up and make a coffee is write for an hour or two, because then even if you don't achieve anything else for the rest of the day, you've still put something in.

It takes a long time to write a book, but if you spend an hour on it every day, it's only a year or two years to write a book. I think that that's important to me.

The other thing that makes my day a little bit different is I only check email twice a day. I use this tool called Batched Inbox, which means I only get emails in at 9:00 a.m. and 5:00 p.m. That's nice because rather than having emails drip in all day and interrupt you, you sit down and deal with 20 or 30 emails at once. It doesn't take you very long, it doesn't interrupt other stuff.

## Tidyverse plans and retrospective reproducibility

**Interviewer:** Yeah, great habits for, I guess, a productive day. You've been working on tidyverse for some time now, and what can we expect from it in 2019?

**Hadley:** One of our goals this year is to not do any big new things, but to make lots of smaller things work together better. A lot of it, we call it spit and polish, making things fit together, getting rid of lots of little bugs.

![A close-up shows Wickham speaking as he describes fixing small bugs and making packages work better together.](images/00137.jpg)

Wickham discusses tidyverse improvements.

I think next year we're going to tackle some bigger things. I think two of them—the first one is this vctrs package, which I talked about in my keynote today. I don't think that's going to directly impact how data scientists use R, but it's going to help us write code that throughout the tidyverse is more consistent and easier to use, and we'll fix a bunch of smaller bugs in dplyr and tidyr and purrr.

The other thing I've been thinking about more is reproducible research and how can we make it easier to make sure your code is reproducible, and code that you wrote six months ago, how can you easily rerun that today even if a bunch of the packages that you use have changed? I like this idea of retrospective reproducibility.

I think today you can do prospective reproducibility pretty easily. If you decide from day one this is a really important project and you want to do it reproducibly, you can. But typically that's not how you discover you need to make your code reproducible. Typically it's you go back to code that you wrote six months ago and it doesn't work and you're like, “Oh, this is so frustrating. I know it's a package that's changed, but I don't know which one.”

We're trying to think about how can we automatically capture information so you can roll back and say, “I want to roll back to where I was six months ago in terms of packages,” and have this code just—

## Learning R through practice and community

**Interviewer:** Awesome. I also caught this part in your lecture where you were saying how some older packages or some other programming languages will have bugs that you don't see if you don't know the theoretical side of things. What would you say, should you first learn theory and then do practice, or should you first do practice and do theory, or are they both okay?

![She holds the microphone between herself and Wickham as he listens.](images/00255.jpg)

The interviewer asks about theory and practice.

**Hadley:** I think most people are better off learning the practical side of things first because it keeps you motivated. Like when you're learning R, I think the way you should start is by learning visualization because it's fun, you see something, you get this immediate payoff. Whereas if you start by learning the theory, most people don't find that very interesting and it's hard to keep your motivation up.

There's certainly some weird people like me who really like to go into the theory, but I think that's the exception rather than the rule. Always better, whenever you're teaching, whenever you're learning, start off with practical things that keep you motivated, keep you digging into the details, and help you deal with all of the little frustrations you face along the way.

**Interviewer:** Great. We can add here the question: your top tips for learning R and doing R for maybe beginners or maybe even advanced people.

**Hadley:** I think for learning R, or for learning anything really, the two most important things are, first of all, accept that you're going to get frustrated. If you get frustrated and you have a hard time, don't blame yourself. It's not that you're stupid or it's not that you're not capable of programming. You're experiencing exactly the same thing that everyone experiences.

You have to accept that you're going to get frustrated, you accept you're going to be bad at it for a while, but you have to keep going anyway. To do that, I think one of the most useful ways is to not learn by yourself, but find other people, find a community that you can learn along with.

I think maybe that's finding a local R meetup or an R-Ladies meetup if you're an R-Lady, and there's other things. There's a really neat R for Data Science online community organized around my *R for Data Science* book, which is a really fun community that will keep you motivated when you get stuck. Maybe no one else will know the answer, but at least they'll be like, “Hey, this happens to all of us, don't worry about it, keep on going.”

## R and Python collaboration through Ursa Labs and Arrow

**Interviewer:** Yeah, great tips, thank you. This is the question we had: is R merging with Python in the near future, or should we not expect that?

**Hadley:** It's not going to merge. I think over time we're going to see the R and Python communities collaborate more. One of the recent projects that I've been involved with is this project called Ursa Labs, which Wes McKinney, the author of pandas, the very popular Python data manipulation library, is working on.

Ursa Labs is hosted by RStudio. We provide the infrastructure; we're paying for Wes and some engineers. Hopefully there'll be other people contributing as well in the future. But what we care about as a company is, we're called RStudio, we love R, we think it's awesome, but we also want to make it as easy as possible to interoperate with other communities like the Python community.

![A close-up shows Wickham speaking about RStudio's support for Ursa Labs and interoperability with Python.](images/00456.jpg)

Wickham discusses collaboration across language communities.

There's thinking about how do you transfer data as easily as possible between different languages. That's Wes's current project; it's called Arrow. It's all about how do you store modern data science data in memory as efficiently as possible, and then how do you share that across programming languages.

Then we've got a bunch of other projects at RStudio, hopefully making it as easy as possible if you mostly use R but use a little bit of Python, to make that easier, and then our commercial products to make it easy to publish both R notebooks and Jupyter notebooks as well. Not merging, but definitely coming closer together.

## Making package conflicts explicit with conflicted

**Interviewer:** Yeah, great. Do you have something to add maybe?

![Seated opposite the guest, the interviewer holds a microphone between them; a wall of company logos is behind them.](images/00498.jpg)

The interviewer asks the guest if he has anything to add.

**Hadley:** I think one other thing I'd like to talk about, because I just released this package and there'll be a blog post about it very soon, is a new package called conflicted. The idea of the conflicted package—normally in R when you load two packages and both of those packages have a function with the same name, the last loaded package wins.

That can be really confusing because sometimes when you update a package it adds a new function that overrides a function you previously used, and you don't get a nice error message, you get something really cryptic because now you're giving completely the wrong thing to your new function. The goal of the conflicted package is to make any conflicts like that, any ambiguity like that, an explicit error message to force you to resolve it.

It feels a little bit weird to me that sometimes the right thing is to loudly throw an error, but I think conflicted solves this whole class of problems by making them explicit. Try out the package and stay tuned for the blog post in the near future.

**Interviewer:** Awesome. We can also link the blog post in the video, and thank you so much for the interview and thank you for coming to the conference.

**Hadley:** Very welcome, thanks for having me.

**Interviewer:** Thank you.
