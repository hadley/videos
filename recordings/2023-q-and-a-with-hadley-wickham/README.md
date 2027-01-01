# Q&A with Hadley Wickham

**Jon Harmon:** Welcome, everyone. Today we're having a conversation with Hadley Wickham, chief scientist at Posit, the company behind RStudio. Hadley is the author or co-author of several books, and hopefully I'll remember to list all of them this time. We have R for Data Science with Garrett Grolemund, now joined by Mine Çetinkaya-Rundel for the second edition, ggplot2: Elegant Graphics for Data Analysis, joined by Danielle Navarro and Thomas Lin Pedersen for the third edition, and R Packages with Jenny Bryan. The two books we're focusing more on today are Advanced R and Mastering Shiny. He also has a book of cocktail recipes, but I think that one's harder to buy these days. Of course, he also leads the tidyverse and r-lib open source development teams and contributes to a wide array of packages.

## Layoffs at Posit

**Jon Harmon:** I want to start by getting the elephant in the room out of the way. What can you tell us about the recent activities at Posit, and specifically, how do you think it might impact our package development and our RStudio IDE?

**Hadley:** Unfortunately, as many of you have probably seen, we had to do layoffs at Posit across the whole company. We laid off a little under 10% of our employees for all the reasons that companies normally do layoffs, which is our expenses were higher than our income, unfortunately.

![Wickham appears on camera in front of a bookshelf.](images/00115.jpg)

We tried everything we could to avoid that, but unfortunately, we had to let some really awesome people go. Hopefully our loss will be someone else's gain. Everyone we were super sad to lose, and I'm confident they'll be awesome employees at other companies.

## Data masking and learning tidy eval

**Jon Harmon:** Our first section of questions are all focused around metaprogramming. We had a question from Colin about where the term data masking came from. He says it seems more like it's environment masking, and the latest cohort of *Advanced R* was a little confused by that choice of wording in the book. Any thoughts on that?

**Hadley:** I guess it depends on whether you think about what is being masked versus what is doing the masking. I'd say data masking because it's data that's masking things that are in the environment.

![Wickham speaks from the same room, seated in front of a bookshelf.](images/00221.jpg)

**Jon Harmon:** That makes sense.

**Hadley:** I'm trying to think if I remember anything else we talked about, where it came from. I think there's not much. It's a technique that's used in quite a few places in base R, but I don't think it has a consistent name there. I think we call it data masking because you've got a data frame that's going to mask variables in the environment.

**Jon Harmon:** Next up, in that same vein, we had a question from Arthur about tidy eval, metaprogramming, quosures, data masking. There's a lot of jargon for would-be developers building on top of the tidyverse.

Do you have any thoughts or plans about any more simplification? The embrace came in and made things a little simpler. Is there any more that you're working on, or is that just the way it is at this point?

**Hadley:** I don't think so. There's always a possibility at some point in the future we'll realize, oh, we can make it much simpler by doing this. But that said, it's not something we're actively thinking about at the moment because we do believe it's pretty simple now, especially with embracing, and since in most cases you don't need to know what quasiquotation is and unquoting and all that kind of stuff.

But I think it's always tough. We always think about this a lot when we think about introducing new vocabulary, like, is it going to be worth it? I think for tidy eval in particular, we've tended to err, I think, more on the side of creating new vocab so we can be more precise about it.

There is more of a burden when you start learning it, but that hopefully pays off because it forces you, like, you have to think about these things that you've never thought about before. And it's really hard to think about things that you don't have some name, some word to hang that idea across in your brain.

I don't know, I'd say I don't think we've introduced more jargon than we need. It's more that we've introduced these new concepts and then we had to give them names. Maybe we'll come up with fewer concepts in the future, but it feels pretty minimal to me right now. Although of course, at every point, it's always felt the most minimal, otherwise we wouldn't have introduced it to the community.

**Jon Harmon:** Fair enough. Along those lines, we have a question from Colin and another one from Arthur that's related: Are there any additional resources you would recommend to learn more about metaprogramming in R? Or Arthur asked, is there any plan for a spiritual successor to the tidy eval book? The rlang vignettes are good, but an rlang cookbook could be better. For example, cases for when you might still want to use `enquo()`.

**Hadley:** I would say the best place if you want to get started is the functions chapter in the second edition of *R for Data Science*, because the data frame functions section in particular gives you what I think is now the minimal motivation for tidy eval and introduction to it.

I think once you get beyond that layer and want to go deeper, then *Advanced R* is probably your best option, which unfortunately means you now have to go much deeper and think more about the underlying data structures and stuff. But I think it's hard for me to see what would go in the middle. I think we've covered all of the most common cases that would go in a recipe book. Also, I think the dplyr programming vignette has quite a few recipes as well.

If you want to go beyond that, you're going to have to start inventing it yourself. To do that, you're going to need to learn a bit more about the lower-lying tools, unfortunately.

## The role of vctrs in the R landscape

**Jon Harmon:** Next we have another question from Colin because he put a bunch in here. Where does the vctrs package fit within the R landscape? What problem is it attempting to solve?

**Hadley:** I would say it's mostly about bringing consistency to tidyverse packages so that when you're combining two vectors of different types, regardless of which package you're using, you get the same logic. Our hope is that consistency, even if you never learn about the theory, makes it easier to build your own internal mental model for what's going on to make more accurate predictions in the future.

I don't know, I think vctrs is one of these packages where R Core has responded to it to some extent so that some of the major motivating reasons we created it are less important now, like that you can now concatenate two factors together in a useful way, stuff like that. I still think the theoretical underpinning of vctrs is much cleaner and it makes it easier: a smaller set of key operations that you need to implement. Once you've implemented that, you get everything else built on top of it.

![Wickham sits with his arms crossed in front of a bookshelf.](images/00605.jpg)

I think some of what we've learned about vctrs has ended up or will end up in the S7 package. We will need to rethink some of what vctrs does as part of that because vctrs does implement its own kind of dispatch mechanism in order to work the way that we want. We could probably use S7 for that now, possibly. But I'm just thinking about that.

## Plans for S7 and its place in R

**Jon Harmon:** That is a perfect transition because the next question is, what are the plans for S7 in the future? How active is that development and where will it fit into the ecosystem of the various OOP systems?

**Hadley:** That reminds me that I need to put that on my to-do list. I think we're very close to a CRAN release.

![Wickham is seated on camera, with books and decorations behind him.](images/00678.jpg)

It's a matter of kicking it over, doing the release process to get it working. And then thinking, I don't know, I need to remember how much it uses some—we've got some patches in R 4.3 to make it work better. I need to recall or do some work to think about: Is there additional stuff you need to do if you want to use S7 in a package that you want to work on earlier versions of R?

But I think S7 is certainly a replacement for S3. There's absolutely no reason not to use it compared to S3. It has nicer syntax, it's better documented, it fixes a bunch of weird and annoying edge cases in S3.

And then I think even S4: it fills in enough of the gaps in S3 that S4 was created to fill in, but it does so in a much simpler way that I think is easier for most people to understand. I think it's superior to S4 as well. It's still not even on CRAN yet, but it feels pretty solid to me. I think the fact that we have folks from R Core and Bioconductor and tidyverse and rOpenSci and other folks in the wider R community thinking and commenting on it, that it's a strong design and it fixes the problems that we wanted it to fix.

It's still the same style of OOP programming as S3 and S4, the generic function style. It's complementary to R6 in many ways. I should say that originally this package was called R7, and we decided to change the name because it seemed like a successor to R6, which it is not. We stuck with S7 even though it is completely unrelated to the S programming language. But it is, I think, the best parts of S3 and S4.

I think once that package is on CRAN, in the tidyverse, we'll start experimenting with using it in various places. Typically that will start in packages that are on the edge of the ecosystem rather than packages that are at the very core that flow out to everything.

But I don't know, I dip back into S7 every now and then. Obviously I have nowhere near as much experience using it as S3, but I find it much easier to remember how it works, and the way you define classes and methods, I think, is much more straightforward and obvious to new folks.

**Jon Harmon:** Great. Is the plan still for that to eventually become part of R, or do you think it'll always be a package?

**Hadley:** Yeah, I think that's still the plan. Obviously the next step is to get it onto CRAN and get more experience with people using it. I think it's easy to miss the fundamental disadvantages of having a package embedded in R itself, which is that you can only update that package every time R updates. It's a much slower release cycle and you're tied in with all this other stuff. We want to get this package as solid as possible before we get it into base R.

There's also some open questions. This is a package that we have developed so that when you're using the package, there's very few dependencies. But when you're developing the package, it still uses roxygen2 and testthat and all of the developer tooling that we are used to and find it hard to live without. There's open questions about what that means if this gets incorporated into base R. Does that mean it has to come off GitHub and go into SVN and all this other stuff, which will take some time to resolve?

## The Tidyverse Design Guide and other guides

**Jon Harmon:** That's good to know. I've got, I think, one more in this *Advanced R* side of the world, and then I'm going to switch over to some Shiny-specific things for a bit, and then we'll see where we go from there. Tangentially, the *Advanced R* side of the world: is the *Tidyverse Design Guide* book ready for readers? And if yes, are developers outside Posit supposed to be part of the audience of that?

![The interviewer, wearing headphones and a red bow tie, asks whether the guide is ready for readers outside Posit.](images/00981.jpg)

**Hadley:** I would say some chapters are. The goal is to turn this into a book that's accessible to anyone in the R community. That is the next book I'm going to be working on. Hopefully I'll be doing some updates to that.

**Jon Harmon:** Strongly along those lines, would comments be helpful, useful?

**Hadley:** I think so. There's no point in commenting on a chapter that's clearly unfinished to complain about the grammar or the reasoning or the logic. If the chapter does seem to be pretty complete, then I think comments of that nature are useful. Also, at some point I will start polling for examples and, like, give me your design quandaries so I can analyze them and either answer them with links to the things in the book or write new stuff.

**Jon Harmon:** Will you be putting those polls out on Mastodon or?

**Hadley:** Definitely won't be Twitter, but hardly anyone on Mastodon. I don't know, I think I might try. I think this book might be a good fit for Substack or something where I syndicate chapters every couple of weeks.

I might experiment with that because I think that's a good way—this is not going to be a book, by and large, that you're going to want to read from start to finish, but it'd be something where it's useful to get this drip-feeding into your brain every now and then. It's going to be a lot more in discussion and talking with other developers about their thoughts and stuff. It's going to be heavily motivated by our experiences designing packages in the tidyverse and r-lib. It's not really about the tidyverse.

Hopefully I can figure out how to include some of this stuff where there's genuine differences of opinion on folks on my team and folks outside the team. There are very few places where there's one correct answer. This is more about how do you analyze the trade-offs, how are you aware of the different options, and how do you pick between them.

**Jon Harmon:** Great. To wrap up on that thought, how do the *Tidyverse Style Guide* and the new *Tidy Team Code Review Principles* book fit in? Are those more aimed internally, or do you think those are useful outside of the team?

**Hadley:** I think they're quite useful outside of the team, and we've written them mostly for people outside. The *Tidyverse Style Guide*, I think, is now one of the few style guides out there you can choose to follow. Google uses the *Tidyverse Style Guide* now, which is a pretty nice selling point.

The code review guide, some of that was written for us to force us to codify our principles. Quite a lot of it is written so that when people ask the same question again and again, we can do something rather than writing it. And some of it is the hope that people will base their own work on this as well. Because we maintain so many packages and have hundreds of potential contributors, it's a bit different to most packages.

## What could change in Mastering Shiny

**Jon Harmon:** Switching over to Shiny for at least a little bit. First question I have here is if you were to write a new edition of *Mastering Shiny* right now, what new things or chapters would you include, if anything?

**Hadley:** That's a good question. I'd say *Mastering Shiny* is the book that is least loaded in my head. I find *Mastering Shiny* particularly useful because when I have to go write Shiny apps, I can read what I wrote and remember it.

I think the stuff that's changing at the moment that isn't really reflected in *Mastering Shiny* is the UI side of things. I think that's still my sense from conversations with the Shiny team, that this is still in flux to some extent, and they're still thinking about how can we visually refresh the design of Shiny apps in general? How can we make it easier to bundle various more complex components? I don't know if there's anything I would specifically update now, but certainly the stuff coming in the future.

I think there's been some changes like testing as well. It's probably worth documenting, although the way that I think you should test Shiny apps is not the way that the Shiny team recommends you test Shiny apps. It's a little different there anyway. I think those are the main things.

![The interviewer smiles as the discussion turns to differing approaches to testing Shiny apps.](images/01359.jpg)

Obviously the big things that the Shiny team has been working on lately are Shiny for Python and then the Shiny Visual Editor. The Visual Editor, that's probably worth some discussion in the book, but I don't know, the goal of the tool is to avoid having to use a bunch of extensive documentation. You can drag and drop to use it. That'd certainly get mentioned in the book. And obviously Shiny for Python will need its own book at some point.

**Jon Harmon:** That is anticipating the next question of, has Joe Cheng convinced you to write a Shiny for Python book yet?

**Hadley:** No, I think I've begrudgingly offered that if they can't find anyone else to do it, I would probably write it for them. But I don't want to have to learn Python, and I think we worry a little bit that if I wrote *Mastering Shiny for Python*, then people would freak out and be like, “Oh my God, Hadley hates R, he's just using Python now, it's the end of the world.” I hope it's not me. But I think we'll probably find someone.

## Shiny for Python and the reactive model

**Jon Harmon:** Yeah, I don't think you're wrong about that reaction. In that same vein, has there been a surge in the Shiny user base due to the support for Shiny for Python and RStudio more widely supporting more of Python generally?

**Hadley:** I wouldn't say a surge. I'd say we're seeing slow growth. I think it's much easier for us to introduce new stuff in the R community because people know who RStudio/Posit is, and when we release something, people will try it out regardless of its merits.

To some extent, we've already built up enough goodwill in the R community that folks are willing to take it when we say something is important and useful. People are willing to take us on our word. That's not the case in the Python community. We're still relatively newcomers.

On top of that, there's much, much bigger competition in the Python space, like Streamlit and Dash. Streamlit got bought by Snowflake for like $800 million. There's these very popular frameworks with a lot of money behind them already.

![Hadley Wickham speaks from an office with bookshelves behind him while discussing established competitors to Shiny for Python.](images/01533.jpg)

We are trying to figure out, how do we help Python people understand why Shiny is a good framework and they might want to try it? I think there's an interesting tension because I think Streamlit is and probably will always be easier to get started with than Shiny for Python because it's a fundamentally simple model.

If you just want to slap something together really quickly, it's always going to be easier to use Streamlit to do that because it has this very simple model where it runs from the top of your script to the bottom of your script. You can understand that with that description. Understanding how the reactive graph works is a much bigger job.

But obviously running from top to bottom is not going to work for every script. As you start to get into more complicated apps, I think we firmly believe you have to have something like this reactive model. How do we present that?

How do you show people, like, hey, Streamlit is great, it's really easy to get up and running with, but you're going to eventually hit this brick wall of complexity where your app becomes fiendishly more complicated and it's very difficult to understand where are the performance bottlenecks and how do you fix them?

## Becoming an advanced Shiny developer

**Jon Harmon:** That makes sense. Back in the R Shiny world, do you have any advice on how to continue to become an advanced Shiny developer after *Mastering Shiny*? Do you have any other books you would recommend, documentation, exercises, anything along those lines?

**Hadley:** I think there's one way to continue, which is to get more into the HTML, JavaScript, CSS side. If you really want to dive into the UI development, I think that's one obvious place to go. There are a couple of good books. I have to get what they're called, but I think there's one by David Granjon and another by John Coene about how do you learn these skills to create these really advanced UIs.

But I think the other skill set is this general programming, software engineering skill set of how do I break down this complex problem into simple pieces that I can understand in isolation. Some of that is using Shiny modules, but some of that is writing functions, and some of that is putting everything into a package and testing them so that you can make sure all of these pieces work well in isolation.

![Wickham discusses using modules, functions, packages, and tests to work with individual pieces of an application.](images/01719.jpg)

Obviously I spend most of my life inside R packages, so I see everything through that lens. But certainly it's not hard to start with a package. You just put your R scripts in the `R` directory, and then you get all these tools for free around unit testing and loading your code.

I think that's going to be what pays off. Think how do you make sure the complexity of your app grows either linearly or maybe even less than linearly as the size of your app grows, rather than growing quadratically or worse, which is quite possible to do if you have every single component interacting with every other component. I think those are the skills that you need that really help you as a Shiny app developer. I don't know how you learn those skills except to do it and try things out and fail a few times.

## New editions and in-flight books

**Jon Harmon:** *R Packages* 2e comes out at the end of July. *R for Data Science* 2e, I'm not sure the timeline on that.

**Hadley:** I have a physical copy. Physical copies do exist in the world, which I think means that I'm going to look at this on Amazon to see if it is available to order. Oh, that's also in like three weeks, a little under three weeks.

![Wickham sits in front of a bookshelf. No book listing or physical copy is shown.](images/01833.jpg)

**Jon Harmon:** I've already pre-ordered this. Oh, it says I can have it delivered between the 6th and the 8th.

**Hadley:** It said that earlier for me for *R Packages* as well, so it's interesting. I think they're having issues with their release date system. I think technically also *R Packages*, we finished that slightly before *R for Data Science*, like a day or two before. That should be very close. They should both be coming out very close to the same time.

**Jon Harmon:** Excellent. That leads me to what is the status of the other in-flight books? I guess starting with *ggplot2* third edition. How do you feel about that?

**Hadley:** I don't know, that's rambling along. Probably finished at some point. They've only emailed me once or twice about the status, but that was two years ago now. I'm not in any particular hurry.

One of the main goals of the third edition was to get permission from Springer to put it online. Once I got that permission, I lost motivation because now people can read it online if they want. At some point I'll probably decide to sit down and grind that out, but no plans at the current time.

**Jon Harmon:** Fair enough. Do you have any plans down the road for a third edition of *Advanced R*?

**Hadley:** No plans yet. I guess once we get to the point of being able to write a good chapter about S7, that would be a signal. And then the metaprogramming stuff in *Advanced R* is a little dated now in the sense that it's very much about the fundamentals and we've got these easy-to-use tools now.

But it doesn't feel too bad to me currently. I don't think of it as having big holes. Maybe there's a little bit of stuff we've learned about errors that could go in there, but I don't feel compelled to update it yet.

**Jon Harmon:** Yeah, I guess S7 makes sense as a big piece of what would be new there.

**Hadley:** Yeah, and then I think this design guide feels much more important. That's still, I think, the missing piece. *R for Data Science* tells you how to do data science. *Advanced R* tells you how R works. *R Packages* tells you how to write packages.

But there's still nothing that tells you how to write functions or create good usable interfaces in R. I think that feels like the most important thing. And those are the sorts of discussions that we have internally with my team that I think would be good to surface to the wider world.

**Jon Harmon:** That absolutely makes sense. Is the design guide your main focus or just your next focus as far as books go?

**Hadley:** I'd say it's my main focus in terms of books. I still haven't started on it. Once *R Packages* and *R for Data Science* are done, I need a little bit of a break, but I will start to get the itch again.

## Making data science deployments more reliable

**Jon Harmon:** How about outside of books, what are you working on these days?

**Hadley:** I've been dropping in on various different Posit packages. I've spent a bunch of time on the rsconnect package, making that a bit easier to use, using it purely from the command line, and then making it so you can use renv and not just packrat, making it easier to share environment variables from your local session to your deployment server. In the future, I probably want to keep thinking more about the auth story and how do we make it easier.

I think in general, I've become more interested in what are the challenges that you face as a data scientist trying to get your job done. And mostly that is no longer data analysis, I would say. Now it's more like, I've done this thing, how do I make sure it runs reliably on my deployment server?

How do I make sure the auth is correct? How do I make sure all the package versions are the same? How do I make sure my code gives good error messages? And when things go wrong, how do I make sure that's as easy as possible to debug? All that kind of stuff.

![Wickham speaks from the same room, with books and a plant on the shelves behind him.](images/02185.jpg)

I've worked on rsconnect, I've worked a bit on renv as well. Just thinking more about this wider ecosystem of how do you get stuff done as a data scientist and see how that goes. These are all related to one another.

## Learning, contributing to, and sharing code

**Jon Harmon:** When you come across a new package, what is your process for getting to know the package? How do you identify ways to contribute, and how do you get to know the package in general?

**Hadley:** I would say I do become better at contributing to a package without understanding anything about it or what it does, as part of our policy of, when we make breaking changes in the tidyverse, to go and do pull requests to the packages that are affected. And that means I've gotten better and better at diving in, finding the exact problem, trying to change the minimal set of other things.

Sometimes I run tests and it prints out like 400 warnings, and I'm like, well, I have to fix that warning before I can fix the tests. But trying to figure out the minimal set of changes and going in there with the blinders on and trying not to look at all this other code, which I'm like, why would you do that?

The way I understand code is almost always to rewrite it or edit it. If I really want to get into a package and start using it, I will start reading the code. Often there's a few things that the package hasn't done in terms of our latest development guidelines. I'll often whip through those, update the documentation, switch the tests to the third edition, that sort of thing in terms of generating a bunch of smaller but useful pull requests to assess: is the package developer interested in this sort of feedback or not?

That's the only way I've ever figured out how to understand things, either rewrite them or write about them.

**Jon Harmon:** I was going to say, I feel like one of the ways you get to know something is you write a book about it.

**Hadley:** Yeah, that's the other way. That typically generates a lot of issues and pull requests as well.

![Wickham rests his hand against his chin as he speaks.](images/02359.jpg)

**Jon Harmon:** I guess related to that, in *Advanced R*, you mentioned that one needs to be well-read to improve as an R programmer. What outlets do you use or suggest others use for deciding what to read or becoming well-read?

**Hadley:** That's a good question, but the advice is very generic because it's much easier to say that than to give specific concrete advice. I don't know, I think understanding the tools you use is always valuable, like trying to dig into the source code of the functions that you use frequently, see if you can understand what's going on. There's almost always little things you can do to improve them, whether it's the documentation or something else. Find these little steps where you can get some easy wins and make a meaningful small contribution to things.

Otherwise, reading, I don't know. I also feel disconnected now that Twitter is circling the drain hole with where you find that kind of stuff. I don't know, Mastodon is not the same yet, and I don't know if it ever will be. I feel like there's a vacuum there at the moment.

**Jon Harmon:** Totally agree. I'm looking at some of the newer questions that have come in, and I like this one. This is from Simon, where they ask, “I love your approach to programming, writing lots of shitty code first.” It moved, where did it go? There we go. “How do you balance this approach with feeling proud of showing your code?”

**Hadley:** I don't know how I got to this point where I feel very little shame in any of the code that I produce. Some of that is because I'm a decent R programmer, I would say.

But at the same time, it also surprises me how often I make the most stupidest of mistakes. I'm like, oh my God, how could you have possibly written that code thinking that it'll work? When I look at it like two days later, I'm like, what were you thinking, Hadley?

I don't know, I think some of it is accepting that everyone feels bad about that stuff. Everyone's code can be better. I don't know. I think some of it's also the more you read code, the more crazy stuff you see, and you're like, wow, that's a really unique way.

I don't know, I think you have to be proud of it. I really like this, I think this is quoted in one of my books, but I don't know if I can remember it exactly, but from some Zen monk who says, “You're perfect just the way you are, and you could use a little improvement.” I think that's the right way to think about your code and to not worry about it. If people judge you poorly for your code, then that's on them, that's not on you.

## Making R accessible to non-English audiences

**Jon Harmon:** That is a good philosophy. I like this one. Does Posit have any plans for making R more accessible to non-English audiences? If so, how? For example, making profiles easier, allowing multilingual pkgdown sites, etc.

**Hadley:** That's a good question. I'd say we don't have anything concrete planned right now, but it's something I would love us to do more of. I've put a bit of time into potools, some contributions to the potools package and docs to make that easier. There's a little bit, a tiny amount in pkgdown, so at least you can translate the various headings and stuff.

I think there's a big question about what's the best way to, like, pkgdown I don't think should be multilingual in the sense that you shouldn't be doing this in pkgdown, you should be doing this in the documentation and vignettes. The question is how do you make multilingual documentation and how do you make multilingual vignettes? And how do you do that, what's the right framework for doing that so you can easily keep the translations up to date with whatever the main documentation is written in?

How do you advertise what language each file is written in? How do you make sure people get the documentation that is closest to what they want? How does automated translation play into this all? Is it possible to automate like 90% of this and then have a smaller team of people proofreading and making fixes? Is that more or less rewarding to people?

Then I think there's a lot of community infrastructure questions, like how do you find the people and encourage them and help them form a community? How do you make sure the stuff they're providing you is good even when you can't understand the language yourself? I have many, many, many more questions than answers. Love to think about that more, particularly given the success of the translations of *R for Data Science*. How can we continue to push those further into the documentation and the experience of doing data science when you're not a native English speaker?

![Wickham speaks on camera; no translated documentation is shown.](images/02760.jpg)

**Jon Harmon:** It's an interesting idea. It would be nice to see more. I don't know. I don't have any idea what answers might be, but figuring that out would be great.

## AI code completion experiments in RStudio

**Jon Harmon:** You touched on AI a little bit, the auto translation and such. We had a couple of questions because that's the hot topic these days. The main one was, does Posit have any plans to train a code completion model or integrate any of the open source models like StarCoder into the RStudio IDE? That you can share.

![A speaker wearing headphones and a bow tie appears under the label “R4DS Online Learning Community” while asking about AI models in RStudio.](images/02812.jpg)

**Hadley:** That I can share. The answer to that is yes. I can't give much in the way of details, but we have a bunch of smaller experiments going on in terms of how can we do better code completion in the IDE? Can we create some more chat-like interface in the IDE? And can we or should we be training our own models that are specific to the R community or even specific to the tidyverse?

There's one thing that's in the shape to share publicly, if I can find it. It's chat R. I don't even know. Let's see if I can find it. I can't find it, but there's a package called back in time.

**Jon Harmon:** If you—

**Hadley:** There's a package for chat R. I don't know if it's on. Release has been working on it.

## Meeting people and taking breaks at conferences

**Jon Harmon:** I will be sure to share that with the video and on R for DS if we track that down. I guess to start wrapping up, Posit conference is coming up. Do you have any suggestions for first-time attendees? I guess everyone's technically a first-time attendee because it's the first Posit conf, but assuming that it's related to RStudio conf, others might not be first-time.

**Hadley:** What would I say? I think we do our best to make it a welcoming and friendly conference. I think it's great. It is a great way to meet people, so I'd encourage you to talk to people, something that definitely does not come naturally to me.

But everyone at conf is working in a similar domain. It's a great way to hear about what interesting stuff people are working on and interested in and struggling with.

![Wickham speaks from a room with bookshelves behind him as he encourages attendees to meet others working in similar areas.](images/02983.jpg)

The other thing I think is, don't try and see too many talks. It's exhausting, and don't beat yourself up if you're not paying attention 100% for eight hours. It's fine to take breaks, and everything's going to be recorded later.

I think a lot of it for me, the conference is a mix of catching up with people, meeting new people. I'm not capable of paying attention during talks in a conference. A lot of it for me is, what are some ideas? What are these things I want to follow up with after the conference?

I often skip out on talks and have a nap in the afternoon because being someone who works from home, I now can't survive a day without having a nap. That would be my biggest piece of advice: talk to people and take a nap.

**Jon Harmon:** I think that is good advice for pretty much any conference, that stepping out is okay. You don't have to be on the whole time.

Let's get one more before that. Let's see. There's the R-Sprint coming up at Warwick in August. Do you have any thoughts on what people should work on at that?

**Hadley:** That is a good question. I think I do. I have had thoughts, and I have shared them with my team members who are going to tell them things that I think they should work on, but nothing that's top of my head right now. I think the main thing, again, is to meet people like you, start building a community of folks who can contribute and support each other along the way.

## Writing useful tests and using snapshots

**Jon Harmon:** We have one from Trevin. Is there a good way to get good at testing? Is it something that you just practice at like other parts of code, or are there good resources for it?

**Hadley:** I'm sure, like all of these things, that can't just be about practice. There's got to be some shortcuts, but I do not know what they are. I don't know.

![Wickham appears on camera while saying he does not know of shortcuts to becoming good at testing.](images/03146.jpg)

I'd say I'm at the point where I can say, I think this is a good test, and I can probably explain why. But I'm not at the point where I can identify particularly general principles that you can then apply to your own code.

Because there's some art to testing. I think a lot of the art of testing is trying to make sure you're focusing your effort on the things that are most likely to fail while at the same time not making your code too brittle to changes, so that when you do make a deliberate change, you don't want half your test suite to fail because it's all testing some incidental property. I don't know.

I feel like while I've been working on rsconnect and renv, it's been interesting working on those packages for me because they have a bunch of different kinds of constraints and different problems that have forced me to add new stuff to testthat to make testing easier. That's making me think more about mocking and testing state-changing stuff. I don't have any very well-formed thoughts there yet.

I think that's another kind of missing—maybe we'll get into that with the design guide—but it feels like there's a current hole. We've got plenty of information about the mechanics of testing, but not so much about the philosophy of writing good tests and useful tests and making the whole thing work.

But that is also something I find: when I go into a new package, a package that's new to me, I spend a lot of time getting the tests working more cleanly and faster and more reliably because without the tests, if I don't write a unit test, I'm not capable of writing correct code no matter how simple it is, apparently. I don't know. It's a gap. I don't know of any great resources, but it's something that's in the back of my head.

**Jon Harmon:** I guess to expand on that a little bit, how much do you use `expect_snapshot()` versus something more specific?

**Hadley:** A lot. I use `expect_snapshot()` a lot for testing error messages because typically with an error message, you want to check not just that the error occurred, but it actually gives some actionable insight. The best errors, I think, give you as much context as possible. That means in the error message, you're interweaving code, static text and stuff that the user supplied.

That needs testing to make sure you're generating useful sentences. Snapshot tests, I think, have been transformative for us for that. Now we are testing that code: you look at it, and then it gets reviewed and someone else looks at it. Really useful.

**Jon Harmon:** Great. I think to close things out, we had a question of, do you have a recommended summer cocktail?

**Hadley:** Recommended summer cocktail? I really like a mint julep for the summer. Rather than using fresh mint, which, since we don't have mint growing in our garden, goes bad in, it seems like, three days, I like to make a mint simple syrup, which you do by blanching the mint leaves in boiling water and then putting them in ice because that breaks down the enzyme that turns chlorophyll from green to brown, which you want if you don't want horrible-looking syrup in several days. And then blending it with sugar and water to make a simple syrup.

A mint julep is bourbon and mint served over crushed ice. I think that's a really refreshing cocktail for a hot summer's day.
