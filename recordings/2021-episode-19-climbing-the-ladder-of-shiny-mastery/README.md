# Episode 19: Climbing the Ladder of Shiny Mastery

## Why Shiny was created

**Eric Nantz:** Absolutely. Certainly many in the community, I alluded to it earlier, know you best for your contributions to the tidyverse and many contributions before that. But not many might know about your involvement with the early days of designing Shiny. First, maybe in your own words, why do you think Shiny is so important in the R ecosystem? And then maybe you could elaborate a bit on how you were involved with the early days of Shiny development.

**Hadley:** I don't remember exactly where this fit in the sequence of Shiny development, but I remember Joe and I were in San Francisco together and we visited a bunch of big internet companies like Airbnb and Pinterest and places like that. One thing that came up again and again in our discussions with data scientists was the struggle of turning what data scientists were working on into dashboards that other people in the company could use.

A very common pattern at the time, I think it still exists today, is that the data scientists would do the thing and then they would turn it over to the web development team to make the dashboard. Then there's a lot of back and forth explaining what everything means and how it's supposed to work, and it takes a long time to get on the web development team's schedule. Six months later you finally get the dashboard, and then by the time it's up, it's out of date already.

This was coming up as a very common struggle amongst lots of people. I think that really drove the need for Shiny: how could we give R developers the ability to create compelling web applications that they could then use to surface what they've been working on?

**Eric Nantz:** Great. That's great to hear that backstory. Certainly, for me personally, it's been a huge revolution in my workflow and it's enabled so many opportunities. As you alluded to before, we would always have to hand off these different stages of the analysis to another team, and there might be gaps in timing, gaps in understanding. But now with the data scientist or statistician involved in that end-to-end process of developing these applications, it's been a huge win in collaboration across multiple industries.

You even alluded to the book, which we'll get to, but my industry of life sciences is one of the biggest customers of Shiny. We even had Joe Cheng give a keynote at our first R/Pharma conference, and he was genuinely surprised by all the workflows we were fitting Shiny in. We are very much appreciative of that.

**Hadley:** Yep. I know we've had at least two people thank Joe and say, “You've saved me several hundred thousand dollars. We were looking at hiring a company to do this, and then I started playing around with Shiny, and then over a weekend I created the basic app that we needed.”

![A split-screen interview identifies Nantz on the left and Wickham on the right, with their social media handles beneath them.](images/00293.jpg)

## Writing and learning from Mastering Shiny

**Eric Nantz:** Yeah, it's truly amazing. Both the time and the money and frankly the collaboration enhancements are immeasurable in my book. Speaking of books, I was extremely excited when I heard that you were authoring *Mastering Shiny*. Maybe you could tell us a bit about the backstory and what inspired you to author the book.

**Hadley:** I guess Joe is one of the victims of my book-writing advice, which is, writing a book is, I think, quite simple. All you need to do to write a book is write for an hour or two every morning. That's the secret to how I have written so many books. That's all you need to do.

It turns out that advice, I've given it to a number of people and no one has managed to use it successfully, because I think writing for an hour or two every morning is the hard part. There's something clearly that I've internalized that allows me to do that, which I don't know how to put into words.

Joe had been working on *Mastering Shiny* for, I don't know, a year or two maybe, and I was having a really hard time of it. I thought, I'd love to help him out, love to learn more about Shiny and how it all works. I had an open slot in my book-writing schedule and thought it'd be fun to tackle it.

**Eric Nantz:** Wow, that's certainly an interesting set of circumstances, but it's also maybe a unique time for you where you're writing about a concept or a package here or workflow that, like we alluded to, you've been involved in the early genesis of it. But it sounds like you were learning more about it as you were writing the book. That's pretty fascinating as well.

**Hadley:** It's a great way to learn. The other thing I really like about it is, compared to *R for Data Science*, when I'm writing about something in *R for Data Science* and it feels annoying or hard to use, I feel like I have to stop writing and then go and fix that little thing.

With Shiny, it's someone else's responsibility. I can write about it and say, this is a little bit of a rough edge, not a big deal, just work around it by doing this. I've also filed a bunch of issues and did a number of pull requests to Shiny. But it is nice to write about someone else's work. And that distance is, I don't know, I found that really enjoyable in the writing process.

![Wickham appears on the right in front of a bookcase; Nantz listens on the left behind a microphone.](images/00456.jpg)

**Eric Nantz:** Yeah, I did notice some activity in the issue trackers for not only Shiny but also some of the extension packages like shinytest and others. I knew you were definitely learning and seeing some issues along the way. That's great to have that collaborative development on multiple fronts.

## Software engineering for growing Shiny apps

**Eric Nantz:** You alluded to it early, your previous efforts in authoring, like *R for Data Science* and *Advanced R*. As I've been reading *Mastering Shiny* in the early web form, I have seen themes, at least in my opinion, where you're taking learnings or concepts from how *R for Data Science* is about the analytical workflow, the data science pipeline. And then *Advanced R* is certainly coming from an engineering, going inside R and how it works perspective. How do you think something like Shiny blends those two different frameworks together, in your opinion?

**Hadley:** I think about it a little bit differently to you. I bucket it in my mind a little bit differently. I think of *Advanced R* as being about programming. How does R work as a programming language and how do you do stuff? And then you've got *R Packages*, which is more about software engineering.

How do you write big bodies of code that work and are maintainable and can grow over a longer period of time? And then you've got the data science side. Shiny touches on all of them. You're using Shiny primarily to do data analysis. You've got to learn about this new programming framework of reactivity.

Then, because Shiny has been so incredibly successful, people are writing bigger and bigger apps. You also need to learn a little bit of software engineering so that as your app gets bigger, hopefully the pace of development stays constant. Hopefully, maybe if you're lucky, it increases as you get better at it, rather than decreasing over time.

![In the split-screen interview, Wickham gestures with his hands while Nantz listens.](images/00575.jpg)

If you're working on a coding project and it gets slower and slower and slower to do anything over time, I think that's a sign that there's something wrong with your software engineering process. That's one of the things we see a lot with Shiny apps. People make these incredible apps. We've all been surprised by how far people have been able to go to make these useful apps.

Then we look at the code and we're like, “Oh my God, what are you doing?” It's a testament to, you don't know that much about software engineering and you've created this incredibly useful thing. But it's really difficult for us to look at it and say, “This is what you need to improve,” because it's like you need to go back to step one.

That's hopefully one of the goals of this book, to give people those skills so that you can start off with a simple app and it gets more and more featureful and complicated over time, but it doesn't become this unmaintainable nightmare where you don't understand where the one reactive ends up firing 50 other things. What's going wrong?

**Eric Nantz:** I'm certainly laughing from past experience. I was one of the early adopters of Shiny, and my first, I would say, major app, it was exactly the trap that you alluded to. I built all these different things together, and this was even before modules became a thing, which I'm sure I'll hit on a little bit. Trying to network all that together was a nightmare.

But more importantly, I could not instill what my philosophy was to other collaborators or, frankly, even the future me. It's certainly a lot of these principles that don't come naturally right away, but once you adhere to them, it's a better product and it's a better experience for sure. We can all sympathize with those things.

**Hadley:** I don't want anyone to feel bad about the quality of their code, because the only way you can write good code is to write a lot of bad code. And that's exactly what I have done.

**Eric Nantz:** Oh, yeah. I remember you said that in one of your previous presentations, exactly.

**Hadley:** Yep. Hopefully we can skip you a few steps so you get into good code without going down quite so many dead ends.

## Getting started with reactivity and user interfaces

**Eric Nantz:** Yeah, absolutely. Let's maybe dive into a little bit of the structure of the book. One theme I want to touch on first is you do a great job of talking about what are the best ways to get started with Shiny? Certainly there are resources about it, but it's great to see a recipe-driven approach to how you create your first app.

![The introduction outlines the app’s UI, server function, and reactive expressions. Visible code shows how to install and load Shiny; a table of contents appears at left, with the interview participants in small windows below.](images/00756.jpg)

But my question to you is, as somebody who's getting involved with Shiny maybe for the first time or has basic familiarity with it, what are some of the expectations you think users should have before they embark on this journey as compared to maybe getting into, say, the tidyverse analytical workflow or things like that, in your opinion?

**Hadley:** I think probably the two biggest differences are, you're going to have to learn reactivity, which is a fundamentally different programming model. And it absolutely takes a while to get your head around. Things still surprise me and I have to do little experiments or ask Joe why it works that way.

Then I think the other part of it, which is another area where there's so much to learn, is user interface development. How do you make an app that other people who are not experts can use effectively? I don't get into that in the book at all because that's this huge, huge topic, but really important. But thinking about that and learning a little bit about that I think helps make your apps more effective.

**Eric Nantz:** It's interesting to see the different mindsets that come into play here. What's great about this time in learning Shiny is that there's lots of great resources now that are hitting different themes even in more detail if you need to dive into those worlds. With respect to user interfaces, David Granjon is authoring the *Outstanding Shiny UI*. That's a great place to go if you need to get into the nuts and bolts of that alone.

But when I first started with Shiny, the only resource we really had was the Google mailing list where Joe and others were frequent, and that's how we were trying to learn. It's a much different time now.

## Tidy evaluation and data and environment variables

**Eric Nantz:** Another part of the book that I was really excited to see, as I've been adopting more of the tidyverse-related packages in a lot of my work, including my Shiny app work, is how we can leverage tidy evaluation in developing your backend Shiny code. And you touch on a couple of great concepts that I didn't articulate well in my head before, is that within tidy evaluation you have these constructs of `enquo` and env variables and then these more of the data variables. Maybe you could elaborate a bit more to our audience what that means and how that fits into using tidy evaluation with Shiny.

![The chapter introduces wrapping ggplot2 and dplyr functions in Shiny, with a partial example of an app that filters a numeric variable by a threshold.](images/00906.jpg)

**Hadley:** Tidy evaluation I think has had a lot of ups and downs. And it's true, I think two years ago maybe someone posted on RStudio Community saying, “Is tidy evaluation destroying the tidyverse?”

I think part of the challenge was it was so obvious to us the theory behind tidy evaluation was correct and gave us a lot of power, but it has taken us a very long time to crisply explain: what do you need to know to learn it and to use it? I think what captures why it is so difficult at first is this idea: we use the word “variable” to mean two different things. Until you disentangle those in your head, it's difficult to use tidy evaluation because you don't have quite the right hooks in your brain to hang things off of.

It's the idea that in R we use “variable” to mean two different things. We use a data frame variable, like in the `iris` data frame there's a variable called `Species`. We also use it to talk about objects that exist in environments in R, like the `iris` data frame is a variable in the `datasets` package, for example.

The thing that I think makes tidy evaluation challenging is now you've got this abstraction. You've got the name of a data frame variable stored in an environment variable. First of all, until you've separated the two types of variable, that doesn't even make sense. You've got a variable that's stored in another variable. What does that even mean?

But it's that indirection that's at the heart of tidy evaluation: being able to capture, this is the name of a variable, a data variable, I'm going to put it in an environment variable, and later on I'm going to use it in the context where it's going to be a data variable again.

My hope is once you get that idea in your head—and the great thing about tidy evaluation, from a user perspective, is that you can use data variables and environment variables interchangeably. When you're subsetting a data frame, you can say `Species` equals, you don't have to say `iris$Species`. But it's that ambiguity that then makes it hard to program with.

The basic idea is once you've identified what's a data variable, what's an environment variable, you can now use these pronouns called `.data` and `.env` to be explicit about where things are coming from. Then after that I think things relatively naturally fall out, at least for the case of using it in Shiny apps, which is a slightly simpler case than all of the general possible cases you might want to use it in.

**Eric Nantz:** It reminds me, back when I was taking one of your workshops at RStudio::conf, it was a couple years ago when you were doing an advanced tidyverse workshop. When you were talking about tidy evaluation, at that time it didn't click with me, this concept with the different types of variables. But now after reading this chapter, if you start there, then you're able to decompose it successfully. It becomes much easier to harness than maybe when I first tried it a couple years ago.

I know you alluded to you've learned a lot along the way, you and others on the team. But I think it shows in how you've authored the material here. I think it's a great win for Shiny authors to leverage these concepts effectively, especially if you have backend code that's doing data processing, data manipulation, and you have functions that are already doing this kind of thing. You don't have to mentally shift to a different paradigm if you want to use it again. Like I said, that was extremely exciting for me to see.

**Eric Nantz:** Am I an expert at it? Certainly not yet, but I know enough to be dangerous, as they say. It's been exciting to learn about that.

## Understanding the reactive graph

**Eric Nantz:** The other concept you alluded to that I think is the most fundamental in Shiny, in my humble opinion of course, is reactivity. It's what distinguishes it from a regular R analytical workflow here. What's your opinion, you alluded to it a little bit, on some of the more challenging aspects of reactivity that users need to grasp across the different spectrums of experience that someone might have with Shiny?

![The introduction describes Shiny’s apparent magic and argues that a mental model of reactivity helps users predict behavior and debug problems.](images/01183.jpg)

**Hadley:** I think reactivity is challenging because when you start using it very simply and very initially, it's like magic, but it works. You don't build up a mental model of what's happening. Your outputs update automatically as your inputs change. If you've never thought about it, it feels like that's obviously how the world should work.

But as your app starts to get more complicated, you need to start to make that reactivity maybe a little bit conditional. You only want to update this thing if that thing is true. It's very easy to get yourself into the state where you have no idea what's going wrong and it's magic, and you're randomly changing things in the hope that it'll fix your app.

I think at that point, you have to sit down and say, now I'm going to spend a little time trying to understand the theory. That's when I think starting to think about the reactive graph and the arrows connect—that's what I picture in my head when I'm looking in a Shiny app: how do all of these things connect together? The clearer you can make that, both in terms of your internal mental model and how easily you can see that by reading the code, I think the better you become as a Shiny developer.

**Eric Nantz:** It's definitely a learning journey. Lots of things I learned the hard way, especially as you start mixing the concepts like reactives and observers and trying to figure out, where do things launch, at what point? There's nice tooling available that you alluded to in the book as well on drawing that reactive flow, even in your head, on paper at first, but then verifying: are your assumptions correct with things like the reactlog package that Barret Schloerke has been offering?

It's definitely getting easier to find those issues, but boy, that's the biggest debugging nightmare sometimes. It's not so much an error, but it's not firing at the exact time I want it. That can be a frustrating experience. But I think with experience in reactivity, it hopefully gets a bit smoother.

**Hadley:** I think one of the most common mistakes I see people doing is putting too much non-reactive code in the server function. If you've got to do a lot of complicated data cleaning or data analysis that doesn't depend on reactivity, you're better off pulling that out into a separate function so that your server app almost becomes the connections in the reactive graph. Then the more you can condense that down and make it a very crisp declaration of the reactive graph, the easier it is to understand what's going on.

**Eric Nantz:** Yes. I wish I could mark 100 stars next to that one comment because too many times I see people put these absolutely massive server files inside reactives. It's so hard to decompose where the problem resides. Or if you can factor out that backend logic in dedicated functions, then it's much easier to debug at those points when you need it, but then to rule out if that's the problem or not.

I think that's another thing that comes through experience and, like you said, the software engineering principles. But certainly when I started with Shiny, it wasn't natural yet. But now the value of decomposing and making things more articulate in your intention of where you want to use backend logic and make your server files, whether they're in modules or in the overall server construct, easier to understand and easier to reason with, it can only lead to better things.

**Hadley:** Those skills transfer to any place you're writing code. The better you can get at extracting out a clear, concise idea and isolating that so you can think about it separately, the better a programmer you become.

## Using reprexes to isolate problems

**Eric Nantz:** On that thread of learning and maybe getting help along the way, I was again very excited to see that you have a great section in the book about how you can effectively get help with Shiny. This is where the concept of reproducible examples comes into huge play. For me personally, Shiny has always been one of the more challenging areas to develop a reprex for.

![The page recommends a small reproducible example that others can run, and shows partial code for a Shiny app with a numeric selection and a plot.](images/01460.jpg)

But maybe you could touch on, if you don't mind, on top of what you're authoring in the book for reprexes, what additional advice do you have for Shiny developers to help create effective reprexes when they're facing issues of, say, reactivity or anything like that?

**Hadley:** I think, to emphasize, to me, the reprex is the tool that I use. If there's a problem, you want to isolate, figure out exactly where the problem is. The more you can throw stuff away to get to the heart of a problem, the easier it is going to be to figure out what's gone wrong.

As the author of the app, you can do that more easily than anyone else because you know what's going on. Whereas if you want someone to help you and then you give them a thousand lines of code and one of those lines has a problem, it's really difficult to figure out what's going on.

It's going to be frustrating when you make your first reprex, it's slow and annoying, but it's absolutely a skill. You get better at it over time and then it makes it easier for other people to help you, and then you discover 90% of the time when you make a minimal reprex, you're like, oh, now I know what the problem is. It's obvious now. You don't need any sophisticated programming knowledge once you've got down to the heart of the problem to recognize what's gone wrong.

That's why, like everything we do, whenever we have a problem we always start with a reprex and trying to narrow it down to the smallest amount of code. I think as you get better at it, it's something I now like—it's fun.

It's definitely better when people come up with a minimal reprex themselves, but it is something I enjoy: here's 100 lines of code, now I'm going to get it down to the three lines of code that illustrate the problem. That's a fun little game.

**Eric Nantz:** The learning journey that I'm on is, as I develop these apps with, say, 5–10, maybe 20 modules inside, and they're all networking with each other, passing things back and forth, that when something goes wrong in one of them, how I can isolate it to maybe that one specific module, to find the best way to do a reprex that cuts off the fluff that it doesn't need if I want to post to, say, RStudio Community or somewhere else.

Admittedly, that's the part I'm probably the weakest in because when I deal with issues at Shiny at my day job, people usually go to me for the Shiny questions. I don't have all the expertise, or I'm trying to develop it, but then if I want to get help, I got to figure out how to decompose a lot of that other unnecessary logic that isn't impacting the problem. I'm certainly going to be practicing that, but that's a journey I'm on currently.

**Hadley:** I think that also helps you, as you do that more, you'll get a better sense for, when you start designing something, there's a little voice in the back of your head: am I going to be able to debug this later, and could I make the design a little simpler? I forget where this comes from, but there's a saying: it's always harder to debug code than to write code.

If you write code that is like you at your smartest, you're not going to be smart enough to debug it. You can't write code at the peak of your abilities because you won't be able to debug it. You've always got to claw it back a little bit so if something goes wrong there's a little intellectual headroom for you to deal with it.

**Eric Nantz:** I had a situation with a colleague yesterday. We were debugging a Shiny issue, and I think he was very smart in how we got to that piece, but then trying to decompose why something wasn't firing, we ran into all sorts of hurdles. I think we walked into that one whether we liked it or not.

## Collaborating on complex Shiny apps

**Eric Nantz:** A couple more things I wanted to touch on: from a developer perspective, what we're seeing now, especially in the industries that we see Shiny prevalent in, is that we're often working with multiple teammates on even a single Shiny app as they get bigger in complexity. We may have different parts of the logic that are more for ingesting data versus doing some analytical workflow, maybe with HPC technology.

This reminds me of the example that you outlined in the module book where I was networking all this different workflow together. In that case I was the sole developer, but now sometimes I got multiple members helping me. But maybe you could let us know from your experience in developing the tidyverse with your team at RStudio, what are some thoughts about enhancing the developer type of collaboration as you're engineering these more complex apps?

**Hadley:** I think there are two things that feel particularly important to me. The one is trying to decompose things as much as possible and then having a few connection points between them so that people can work largely independently on different parts at the same time. They're only connected in these few ways, so it's relatively easy to iterate on one thing and not break everything else.

That's, I don't know, maybe the hardest software engineering skill: figuring out how to decompose things into independent pieces. You do it wrong for a long time and then slowly you get better at it. I wish there were some shortcuts, but I don't know them either.

**Eric Nantz:** I know for me, when I knew an app was probably going to be bigger than I initially anticipated, I would even use modules in the case where maybe that module is called once because that's still a separate piece of code that another developer could work on and I could work on something different. But then I could be the one that brings it all together and we can do that in parallel. That's certainly been a huge win for me.

**Hadley:** I think the other part is investing in shared conventions so that while most of the time you stay in your lane, if you do need to touch someone else's code, it's very natural. It feels like it's your code, it uses the same style, it uses the same conventions. You can drop in and understand how it works.

I think that's something that we have in the tidyverse team. The things we spend the most time discussing are those big-picture design ideas so that while, by and large, everyone maintains their own set of packages, anyone can jump in and easily make a fix. They know what the policies around naming things are, they know how to document, they know what the basic style is. It makes it much easier to be collaborative.

You don't want to force that kind of tight interlinking where people have to be constantly communicating back and forth in order to get anything done. But when people do want to collaborate, it's easy. It all feels like the code has all been written by one person, even if you might have forgotten how some of the code works.

**Eric Nantz:** That probably was my weaker area in a recent project: we had the whole decomposing of these different distinct components, but then they took a completely different approach architecturally than what I would do in certain parts of the app. It was difficult to reconcile when I brought all that together, to understand what their reason is for that kind of logic and their conventions on variable derivations and everything. That's something I'm going to try to do in the future too, is have a unified developer guideline, developer syntax that we all can follow through, because it is more difficult to debug when it's written from a completely different perspective than what you're used to.

**Hadley:** I find that the other thing I've been trying to do more of lately is when I make a small breaking change in a package, I will do pull requests to all of the packages that it affects. That's been interesting. I think that that's been useful at building my empathy with developers because, as well as breaking it, I'm also doing fixing.

But it's also useful to see what are the things that are working well, what are the things that we've done well about explaining how to develop packages, and what are the things that we could do better at? Because there's some packages that are hard for me to fix because I'm like, I don't know where the light switch is. That makes it very difficult to quickly figure out what the problem is and fix it.

![A split-screen view identifies Nantz as @theRcast and Wickham as @hadleywickham.](images/02008.jpg)

**Eric Nantz:** That's excellent advice. Like I said, I'm going to take a lot of those learnings as I develop more Shiny apps in the future.

## Connecting with the Shiny community

**Eric Nantz:** The other thread I wanted to hit on is more of the community aspect. As we've seen the tidyverse gain popularity and gain traction in the R ecosystem, you have done an excellent job with your colleagues at RStudio on making the onboarding of getting involved with the tidyverse easier. I think of, after the previous RStudio conferences, having the tidyverse developer days where we all could get together and share ideas on fixing issues.

But the Shiny community I think is also gaining a lot of traction. I'm wondering, do you have advice to those maybe getting involved with Shiny on ways they might be able to connect with others in the Shiny community and learn from each other, from your perspective?

**Hadley:** That's interesting. I think one thing that's different with Shiny is how quickly it feels to me like the ecosystem of packages around Shiny has grown. There's dozens, more than dozens, 50–60 packages, more even, that build on Shiny in some way.

**Eric Nantz:** You should see the DESCRIPTION file of one of my bigger apps. It probably has like 45 packages, and more than half of them are Shiny-related.

![Eric Nantz and Hadley Wickham appear side by side. Nantz sits at a microphone in front of a backdrop of R package logos; Wickham sits in front of a bookcase.](images/02104.jpg)

**Hadley:** I think that somehow that makes it like the tidyverse. There's a much stronger locus of control that's centered around my team, whereas I think Shiny is much more diffuse. I think that it's interesting, and I don't know what RStudio could be doing to bring that community together and to keep people talking to each other.

Discoverability pretty quickly becomes a problem. Maybe there is a package out there that will really help you solve the problem you're working on, but how the heck do you find it? And on the flip side, as a package developer, what should you be doing to market your work since you put all this time and effort into it? How do you help people discover it so it can help them?

**Eric Nantz:** It's a big issue, but I'm certainly doing my part with things like this developer series to highlight some of these. But certainly I'm only one person, so hopefully others will be along that journey.

But I know I benefited from the networking I've gotten at various conferences—maybe they're industry-specific—but also putting things out there like example apps. And certainly what RStudio has done with the Shiny contest has been a huge benefit as well. You get to see how people are blending these different packages together. Then you can see unified themes on ones that are appearing maybe more common than others, and you can grok then what are the ones that you think you should be investing in.

But it is—I won't say a Wild West, but there can be a bit of variation in what these packages are doing. You definitely need to have a more honed-in perspective and make sure it's useful for the project you have. But from my experiences, the community's been very welcoming. They love when we report issues, they love when we can contribute pull requests to enhance a package, and I've certainly done that for a few of them. I hope it grows over time, but I think it's an exciting journey to be on for sure.

**Hadley:** I found that there are a few packages that I talk about in the book, and whenever I start using a package, I discover a lot of little things that bug me. I file like 10 issues or something, and the developers are really happy to dig in and fix them, which is awesome.

**Eric Nantz:** Sure. I know that now I'm in a particular industry where I have to keep a lot of things close to the vest, so to speak, but as we start to build examples that mimic real-world usage, that's when we get the opportunity to do more networking with other developers and share our ideas, and maybe for future enhancements. I think we all can benefit from that.

## The book's progress and open publishing

**Eric Nantz:** I guess to wrap things up here, the book is still in progress, but what's your expectation for when it will be finished and in paper form?

**Hadley:** The goal was to finish it today, but I did not make that goal. The goal is to finish it next Friday. That means I'm done with all the big-picture writing. Then it goes over to O'Reilly—they start assembling the book and making sure all the images are the right size and do a bunch of proofreading and stuff.

I think it's probably under six months away now, hopefully. I think probably three to six months away, I'd imagine, before you can get a physical book in your hands. The content on the website is basically done.

**Hadley:** If you've been waiting to start reading it until it's finished, wait no longer.

**Eric Nantz:** I'm one of those people—I'm an early reader, so to speak. It's been great to see the evolution of the different sections in place. As an aside, the open publishing model that started with things like *R for DS* has been so helpful to the R community. I'm so thankful that you followed that same principle here so we could see the development in action and comment on ideas as you were reaching out to the community on authoring certain sections.

![The split-screen conversation continues, with Nantz on the left and Wickham on the right. Their names and social handles appear below them.](images/02353.jpg)

I know you would reach out on Twitter sometimes and say, “Hey, I'm authoring this section, any advice?” That's really been benefiting everybody, I think.

**Hadley:** I love it too because if you sit down to write a book and you get no feedback, it's so hard to keep your motivation high. Even when people are reporting problems or complaining about things, it's still a positive to me because at least they read it and they care enough about the complaint, and that keeps me motivated.

## Investing in code quality and programming skills

**Eric Nantz:** Yeah, getting that feedback is so helpful. I guess one last question to the Shiny audience is, do you have some last bit of advice, on top of course reading *Mastering Shiny*, of how users can level up their skills as they start to transition from that basic familiarity to developing more complex applications?

**Hadley:** I think that the best advice I can give is to make sure that you are setting aside time to improve the quality of your app—not so that what it might do stays exactly the same, but the quality of your code increases. And making sure that you understand why that's important because it allows you to keep the pace of development up over time.

And then also selling it to your boss or whoever: “I'm going to be working on this, there's not going to be any visible outputs, but the ease at which I can maintain this is going to improve and my software engineering skills are going to improve.” If you can regularly invest in your programming skills and your software engineering skills, that's something that compounds over time and you get better and better and better.

**Eric Nantz:** That's an excellent way to wrap that piece of it up. In closing, if anybody wants to get in touch with you either about the book or about anything else, what's the best way they can get a hold of you?

**Hadley:** Twitter and GitHub.

![The split-screen shows Nantz and Wickham with the handles @theRcast and @hadleywickham displayed beneath their respective names.](images/02481.jpg)
