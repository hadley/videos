# Q&A with Hadley Wickham

Welcome, everyone. Today we're having a conversation with Hadley Wickham, Chief Scientist at Posit, the company behind RStudio. Hadley is the author or co-author of several books, and hopefully I will remember to list all of them this time.

So we have *R for Data Science*, which of course the community is named after, with Garrett Grolemund, and now being joined by Mine Çetinkaya-Rundel for the second edition. Oh, and there it is. Excellent. I hadn't checked the dates on that one.

*ggplot2: Elegant Graphics for Data Analysis*, being joined by Daniel Navarro and Thomas Lin Pedersen for the third edition. *R Packages* with Jenny Bryan, which I have pre-ordered. I know that one's coming very soon for the second edition.

And then the two books that, at least theoretically, we are focusing more on today: *Advanced R*, which had the second edition a few years ago, and *Mastering Shiny*. And he also has a book of cocktail recipes, but I think that one's harder to buy these days. So I think that was everything. Oh, yeah, there you go.

And of course, he also leads the tidyverse and r-lib open source dev teams and contributes to a wide array of packages. So thank you for joining us, Hadley.

You're welcome.

All right. So I want to start by getting the elephant in the room out of the way. What can you tell us about the recent activities at Posit, and specifically, how do you think it might impact our package development and our RStudio IDE?

Do you mean about the layoffs?

I do, yes.

Yeah, unfortunately, as many of you have probably seen, we had to do layoffs at Posit across the whole company. And we laid off a little under 10% of our employees, basically for all the reasons that companies normally do layoffs, which is our expenses were higher than our income, unfortunately.

So we tried everything we could to avoid that, but unfortunately, we had to let some really awesome people go. So hopefully our loss will be someone else's gain. Everyone we were super sad to lose, and I'm confident they'll be awesome employees at other companies.

Okay. All right. And now I set up some tags on the questions we have. It's being posted in the chat from time to time.

We have a Slido board where you can ask questions, and I am trying to keep track of them, but there might be more coming in, so let me know. Hopefully I'll find them all.

All right. So our first section of questions are all focused around metaprogramming. So we had a question from Colin about where the term data masking came from. He says it seems more like it's environment masking, and the latest cohort of *Advanced R* was a little confused by that choice of wording in the book. So any thoughts on that?

I guess it depends on whether you think about what is being masked versus what is doing the masking. So I'd say data masking because it's data that's masking things that are in the environment.

That makes sense.

I'm trying to think if I remember anything else we talked about. Where it came from. Yeah, so I think there's not much. It's obviously a technique that's used in quite a few places in base R, but I don't think it has a consistent name there. So I think, yeah, I think we just call it data masking because you've got a data frame that's going to mask variables in the environment.

Okay. All right. Next up, in that same vein, we had a question from Arthur about tidy eval, metaprogramming, quosures, data masking. There's a lot of jargon for would-be developers building on top of the tidyverse.

Do you have any thoughts or plans about any more simplification? The embrace came in and made things a little simpler. Is there any more that you're working on, or is that just the way it is at this point?

I don't think so. I mean, there's always a possibility at some point in the future we'll realize, oh, we can make it much simpler by doing this. But that said, it's not something we're actively thinking about at the moment because we do believe it's pretty simple now, especially with embracing, and since in most cases you don't need to know what quasiquotation is and unquoting and all that kind of stuff.

But I think it's always tough. We always think about this a lot when we think about introducing new vocabulary, like, is it going to be worth it? And I think for tidy eval in particular, we've tended to err, I think, more on the side of creating new vocab so we can be more precise about it.

So there is kind of more of a burden when you start learning it, but that hopefully kind of pays off because it forces you, like, you have to think about these things that you've never thought about before. And it's really hard to think about things that you don't have some name, some word to hang that idea across in your brain.

So I think, I don't know, I'd say I don't think we've introduced more jargon than we need. It's more that we've introduced these new concepts and then we had to give them names. Maybe we'll come up with fewer concepts in the future, but it feels pretty minimal to me right now. Although of course, at every point, it's always felt the most minimal, otherwise we wouldn't have introduced it to the community.

Fair enough. So along those lines again, we have a question from Colin and another one from Arthur that's related about: are there any additional resources you would recommend to learn more about metaprogramming in R? Or Arthur asked, is there any plan for a spiritual successor to the tidy eval book? The rlang vignettes are good, but an rlang cookbook could be better. For example, cases for when you might still want to use `enquo()`.

Yeah, I would say the best place if you want to get started is the functions chapter in the second edition of *R for Data Science*, because the data frame functions section in particular gives you what I think is now the minimal kind of motivation for tidy eval and introduction to it.

I think once you get beyond that layer and want to go deeper, then *Advanced R* is probably your best option, which unfortunately means you now have to go much deeper and think more about the kind of underlying data structures and stuff. But I think it's hard for me to see what would go in the middle. I think we've covered all of the most common cases that would go in a recipe book. Also, I think the dplyr programming vignette has quite a few recipes as well.

So if you want to go beyond that, you're going to have to start inventing it yourself. And to do that, you're going to need to learn a bit more about the lower-lying tools, unfortunately.

Okay. So I guess next we have another question from Colin because he put a bunch in here. So where does the vctrs package fit within the R landscape? What problem is it attempting to solve?

I would say it's mostly about bringing consistency to tidyverse packages so that when you're combining two vectors of different types, regardless of which package you're using, you get the same logic. And then our hope is that consistency, even if you never learn about the theory, makes it easier to build your own internal mental model for what's going on to make more accurate predictions in the future.

I don't know, I think vctrs is one of these packages where R Core has responded to it to some extent so that some of the major motivating reasons we created it are less important now, like that now you can actually concatenate two factors together in a useful way, like stuff like that. I still think the theoretical underpinning of vctrs is much cleaner and it makes it easier: just a smaller set of key operations that you need to implement. And once you've implemented that, you get everything else built on top of it.

I think some of what we've learned about vctrs will also end up in, or has ended up, or will end up in the S7 package. And we will need to kind of rethink some of what vctrs does as part of that because vctrs does implement its own kind of dispatch mechanism in order to work the way that we want. We could probably use S7 for that now, possibly. But just thinking about that.

That is a perfect transition because the next question is, what are the plans for S7 in the future? How active is that development and where will it fit into the ecosystem of the various OOP systems?

Yeah, so I think, reminds me that I just really need to put that on my to-do list. I think we're very close to a CRAN release.

It's just a matter of kicking it over, just doing the release process to get it working. And then thinking, I don't know, I need to remember how much it uses some—we've got some patches in R 4.3 to make it work better. And I just need to recall or do some work to think about: is there additional stuff you need to do if you want to use S7 in a package that you want to work on earlier versions of R?

But I think S7 is certainly a replacement for S3. There's absolutely no reason not to use it compared to S3. It has nicer syntax, it's better documented, it fixes a bunch of weird and annoying edge cases in S3.

And then I think even S4: it fills in enough of the gaps in S3 that S4 was created to fill in, but it does so in a much simpler way that I think is easier for most people to understand. I think it's superior to S4 as well. So I think it's still not even on CRAN yet, but it feels pretty solid to me. I think the fact that we have folks from R Core and Bioconductor and tidyverse and rOpenSci and other folks in the wider R community thinking and commenting on it, that it's a really strong design and it fixes the problems that we wanted it to fix.

Now it's still the same style of OOP programming as S3 and S4, the generic function style. It's sort of complementary to R6 in many ways. And I should say that one of the reasons we were originally talking about—originally this package was called R7, and we decided to change the name because it seemed like a successor to R6, which it is not. So we stuck with S7 even though it is completely unrelated to the S programming language. But it is, I think, the best parts of S3 and S4.

So I think once that package is on CRAN, in the tidyverse, we'll start experimenting with using it in various places. Typically that will start in packages that are on the edge of the ecosystem rather than packages that are at the very core that flow out to everything.

But I don't know, I kind of dip back into S7 every now and then. Obviously I have nowhere near as much experience using it as S3, but I find it much easier to remember how it works, and the way you define classes and methods, I think, is much more straightforward and obvious to new folks.

Great. So is the plan still for that to eventually become part of R, or do you think it'll always be a package?

Yeah, I think that's still the plan. Obviously the next step is to get it onto CRAN and get more experience with people using it. I think it's easy to miss the fundamental disadvantages of having a package embedded in R itself, which is that you can only update that package every time R updates. So it's a much slower release cycle and you're tied in with all this other stuff. So we want to get this package as solid as possible before we get it into base R.

There's also some open questions. This is a package that we have developed so that when you're using the package, there's very few dependencies. But when you're developing the package, it still uses roxygen2 and testthat and all of the developer tooling that we are used to and find it hard to live without. But there's open questions about what that means if this gets incorporated into base R. Does that mean it has to come off GitHub and go into SVN and all this other kind of stuff, which will take some time to resolve.

All right, that's good to know. And then I've got I think one more in this *Advanced R* side of the world, and then I'm going to switch over to some Shiny-specific things for a bit, and then we'll see where we go from there. So I guess tangentially, the *Advanced R* side of the world, is the *Tidyverse Design Guide* book ready for readers? And if yes, are developers outside Posit supposed to be part of the audience of that?

I would say some chapters are. The goal is to turn this into a book that's accessible to anyone in the R community. And that is the next book I'm going to be working on. So hopefully I'll be doing some updates to that.

Strongly along those lines, would comments be helpful, useful?

I think so. There's no point in commenting on a chapter that's clearly unfinished to complain about the grammar or the reasoning or the logic. If the chapter does seem to be pretty complete, then I think comments of that nature are useful. And also at some point I will start polling for examples and, like, give me your design quandaries so I can analyze them and either answer them with links to the things in the book or write new stuff.

Will you be putting those polls out on Mastodon or?

I do not—definitely won't be Twitter, but hardly anyone on Mastodon. So I don't know, I think I might try. I think this book might be a good fit for Substack or something where I syndicate chapters every couple of weeks.

So I might experiment with that because I think that's just a good way—this is not going to be a book by and large that you're going to want to read from start to finish, but it'd be something where it's useful to get this drip-feeding into your brain every now and then. It's going to be a lot more in discussion and talking with other developers about their thoughts and stuff. So hopefully it's a little—it's going to be heavily motivated by our experiences designing packages in the tidyverse and r-lib. It's not really about the tidyverse.

And hopefully I can figure out how to include some of this stuff where there's genuine differences of opinion on folks on my team and folks outside the team. There are very few places where there's one correct answer. This is more about how do you analyze the trade-offs, how are you aware of the different options, and how do you pick between them.

Great. So to wrap up on that thought, how do the *Tidyverse Style Guide* and the new *Tidy Team Code Review Principles* book fit in? Are those more aimed internally, or do you think those are useful outside of the team?

I think they're quite useful outside of the team, and we've written them mostly for people outside. The *Tidyverse Style Guide*, I think, is now one of the few style guides out there you can choose to follow, particularly once—Google uses the *Tidyverse Style Guide* now, which is a pretty nice selling point.

And then the code review guide, yeah, some of that was written for us to force us to codify our principles. Quite a lot of it is written just so that when people ask the same question again and again, we can just do something rather than writing it. And then some of it is just the hope that people will base their own work on this as well. And we have different—because we maintain so many packages and have hundreds of potential contributors, it's a bit different to most packages.

All right. So switching over to Shiny for at least a little bit. First question I have here is if you were to write a new edition of *Mastering Shiny* right now, what new things or chapters would you include, if anything?

That's a good question. I'd say *Mastering Shiny* is the book that is least loaded in my head. And I find *Mastering Shiny* particularly useful because when I have to go write Shiny apps, I can read what I wrote and remember it.

I think the stuff that's changing at the moment that isn't really reflected in *Mastering Shiny* is the UI side of things. And I think that's still my sense from conversations with the Shiny team that this is still in flux to some extent, and they're still thinking about how can we visually refresh the design of Shiny apps in general? How can we make it easier to bundle various more complex components? So I don't know if there's anything I would specifically update now, but certainly the stuff coming in the future.

I think there's been some changes like testing as well. It's probably worth documenting, although the way that I think you should test Shiny apps is not the way that the Shiny team recommends you test Shiny apps. So it's a little different there anyway. I think those are the main things.

Obviously the big things that the Shiny team has been working on lately is Shiny for Python and then the Shiny Visual Editor. And the Visual Editor, that's probably worth some discussion in the book, but I don't know, the goal of the tool is to avoid having to use a bunch of extensive documentation. You can just drag and drop to use it. So that'd certainly get mentioned in the book. And then obviously Shiny for Python will need its own book at some point.

That is anticipating the next question of, has Joe Cheng convinced you to write a Shiny for Python book yet?

No, I think I've kind of begrudgingly offered that if they can't find anyone else to do it, I would probably write it for them. But I don't really want to have to learn Python, and I think we worry a little bit that if I wrote, like, *Mastering Shiny for Python*, then people would freak out and be like, “Oh my God, Hadley hates R, he's just using Python now, it's the end of the world.” So I hope it's not me. But I think we'll probably find someone.

Yeah, I don't think you're wrong about that reaction. Let's see. And I guess in that same vein, has there been a surge in the Shiny user base due to the support for Shiny for Python and, I guess, RStudio more widely supporting more of Python generally?

I wouldn't say a surge. I'd say we're seeing slow growth. I think it's much easier for us to introduce new stuff in the R community because people know who RStudio/Posit is, and when we release something, people will try it out regardless of its merits.

To some extent, we've already built up enough goodwill in the R community that folks are willing to take it when we say something is important and useful. People are willing to take us on our word. And that's not the case in the Python community. We're still relatively newcomers.

And on top of that, there's just much, much bigger competition in the Python space, like Streamlit and Dash. And Streamlit got bought by Snowflake for like $800 million. So there's just these very, very popular frameworks with a lot of money behind them already.

And we are trying to figure out, like, how do we help Python people understand why Shiny is a good framework and they might want to try it? And I think there's kind of an interesting tension because I think Streamlit is and probably will always be easier to get started with than Shiny for Python because it's a fundamentally simple model.

So if you just want to slap something together really quickly, it's always going to be easier to use Streamlit to do that because it just has this very simple model where it just runs from the top of your script to the bottom of your script. You can understand that with that description. Understanding how the reactive graph works is a much bigger job.

But obviously running from top to bottom is not going to work for every script. So as you start to get into more complicated apps, I think we firmly believe you have to have something like this reactive model. And so, how do we present that?

How do you kind of show people, like, hey, Streamlit is great, it's really easy to get up and running with, but you're going to eventually hit this brick wall of complexity where your app just becomes fiendishly more complicated and it's very difficult to understand where are the performance bottlenecks and how do you fix them?

That makes sense. Back in the R Shiny world, do you have any advice on how to continue to become an advanced Shiny developer after *Mastering Shiny*? Do you have any other books you would recommend, documentation, exercises, anything along those lines?

I think there's one way to continue, which is to get more into the HTML, JavaScript, CSS side. If you really want to dive into the UI development, I think that's one obvious place to go. And there are a couple of good books. I have to get what they're called, but I think there's one by David Granjon and another by John Coene about how do you learn these skills to create these really advanced UI.

But I think the other skill set is just this general programming, software engineering skill set of how do I break down this complex problem into simple pieces that I can understand in isolation. And some of that is using Shiny modules, but some of that is just like writing functions, and some of that is like putting everything into a package and testing them so that you can make sure all of these pieces work well in isolation.

So obviously I spend most of my life inside R packages, so I kind of see everything through that lens. But certainly it's not hard to start with a package. You just put your R scripts in the R directory, and then you get all these tools for free around unit testing and loading your code.

And I think that's going to be what pays off. Think how do you make sure the complexity of your app grows either linearly or maybe even less than linearly as the size of your app grows, rather than growing like quadratically or worse, which is quite possible to do if you have every single component interacting with every other component. So I think those are the skills that you need that really help you as a Shiny app developer. I don't know how you learn those skills except to do it and try things out and fail a few times.

Okay. So *R Packages* 2e comes out in end of July. *R for Data Science* 2e, I'm not sure the timeline on that.

I have a physical copy. So physical copies do exist in the world, which I think means that I'm just going to look at this on Amazon to see if it is available to order. Oh, that's also in like three weeks, a little under three weeks.

So I've already pre-ordered this. So yeah. Oh, it says I can have it delivered between the 6th and the 8th.

It said that earlier for me for *R Packages* as well, so it's interesting. I think they're having issues with their release date system. I think technically also *R Packages*, we finished that slightly before *R for Data Science*, like a day or two before. So that should be very close. They should both be coming out very close to the same time.

Excellent. So that leads me to what is the status of the other in-flight books? I guess starting with *ggplot2* third edition. How do you feel about that?

I don't know, that's just kind of rambling along. Probably finished at some point. They've only emailed me once or twice about the status, but that was two years ago now. So I'm not in any particular hurry.

One of the main goals of the third edition was just to get permission from Springer to put it online. And once I got that permission, I kind of lost motivation because now people can just read it online if they want. At some point I'll probably decide to sit down and grind that out, but no plans at the current time.

Fair enough. How about, do you have any plans down the road for a third edition of *Advanced R*?

No plans yet. I guess once we get to the point of being able to write a good chapter about S7, that would be a signal. And then the kind of metaprogramming stuff in *Advanced R* is a little dated now in the sense that it's very much about the fundamentals and we've got these easy-to-use tools now.

But it doesn't feel too bad to me currently. I don't think of it as having big holes. Maybe there's a little bit of stuff we've learned about errors that could go in there, but I don't feel compelled to update it yet.

Yeah, I guess S7 makes sense as a big piece of what would be new there.

Yeah, and then I think this design guide just feels like much more important. Like that's still, I think, the missing piece. *R for Data Science* tells you how to do data science. *Advanced R* tells you how R works. *R Packages* tells you how to write packages.

But there's still nothing that really tells you how to write functions or create good usable interfaces in R. So I think that just feels like the most important thing. And those are the sorts of discussions that we have internally with my team that I think would be good to surface to the wider world.

That absolutely makes sense. So is the design guide your main focus or just your next focus as far as books go?

I'd say it's my main focus in terms of books. I still haven't started on it, but I have not. So once *R Packages* and *R for Data Science* are done, I need a little bit of a break, but I will start to get the itch again.

How about outside of books, what are you working on these days?

I've basically been kind of dropping in on various different Posit packages. So I've spent a bunch of time on the rsconnect package, just making that a bit easier to use, using it purely from the command line, and then making it so you can use renv and not just packrat, making it easier to share environment variables from your local session to your deployment server. In the future, I probably want to keep thinking more about the auth story and how do we make it easier.

I think in general, I've become more interested in what are the challenges that you face as a data scientist trying to get your job done. And mostly that is no longer data analysis, I would say. Now it's more like, I've done this thing, how do I make sure it runs reliably on my deployment server?

So that's like, how do I make sure the auth is correct? How do I make sure all the package versions are the same? How do I make sure my code gives good error messages? And when things go wrong, how do I make sure that's as easy as possible to debug? All that kind of stuff.

So, working on rsconnect, I've worked a bit on renv as well. Just thinking more about this wider ecosystem of how do you actually get stuff done as a data scientist and see how that goes. These are all kind of related to one another.

So when you come across a new package, what is your process for getting to know the package? How do you identify ways to contribute, and how do you get to know the package in general?

Yeah, I would say I do become better at contributing to a package without understanding anything about it or what it does, just as part of our policy of, when we make breaking changes in the tidyverse, to go and do pull requests to the packages that are affected. And that means I've kind of gotten better and better at just diving in, finding the exact problem, trying to change the minimal set of other things.

Sometimes I run tests and it prints out like 400 warnings, and I'm like, well, I have to fix that warning before I can fix the tests. But just trying to figure out the minimal set of changes and sort of going in there with the blinders on and trying not to look at all this other code, which I'm like, why would you do that?

The way I understand code is almost always to rewrite it or edit it. So if I really want to get into a package and start using it, I will start reading the code. Often there's a few things that the package hasn't done in terms of our latest development guidelines. I'll often just whip through those, update the documentation, switch the tests to the third edition, just that sort of thing in terms of generating a bunch of smaller but useful pull requests to kind of assess: is the package developer interested in this sort of feedback or not?

Yeah, so that's the only way I've ever really figured out how to understand things, either rewrite them or write about them.

I was going to say, I feel like one of the ways you get to know something is you write a book about it.

Yeah, that's the other way. And that typically generates a lot of issues and pull requests as well.

Yes. So I guess related to that, in *Advanced R*, you mentioned that one needs to be well-read to improve as an R programmer. What outlets do you use or suggest others use for deciding what to read or becoming well-read?

That's a good question, but the advice is very generic because it's much easier to say that than to give specific concrete advice. I don't know, I think understanding the tools you use is always valuable, like trying to dig into the source code of the functions that you use frequently, see if you can understand what's going on. There's almost always little things you can do to improve them, whether it's the documentation or something else. Find these little steps where you can get some kind of easy wins and make a meaningful small contribution to things.

Otherwise, reading, yeah, I don't know. I also kind of just feel disconnected now that Twitter is circling the drain hole with where you find that kind of stuff. I don't know, Mastodon is not the same yet, and I don't know if it ever will be. So I just feel like there's a kind of a vacuum there at the moment.

Totally agree. I'm just looking at some of the newer questions that have come in, and I like this one. This is from Simon, where they ask, “I love your approach to programming, writing lots of shitty code first.” And it just moved, where did it go? There we go. “How do you balance this approach with feeling proud of showing your code?”

I don't know how I kind of got to this point where I'm basically like, I feel very little shame in any of the code that I produce. And some of that is because I'm a decent R programmer, I would say.

But at the same time, it also surprises me how often I make the most stupidest of mistakes. And I'm like, oh my God, how could you have possibly written that code thinking that it'll work? When I look at it like two days later, I'm like, what were you thinking, Hadley?

So I don't know, I think some of it is just accepting that everyone feels bad about that stuff. Everyone's code can be better. I don't know. I think some of it's also just the more you read code, the more crazy stuff you kind of see, and you're like, wow, that's a really unique way.

So I don't know, I think you just have to be proud of it. I really like this, I think this is quoted in one of my books, but I don't know if I can remember it exactly, but from some Zen monk who says, “You're perfect just the way you are, and you could use a little improvement.” I think that's the right way to think about your code and to just not worry about it. And if people judge you poorly for your code, then that's on them, that's not on you.

That is a good philosophy. I like this one. Does Posit have any plans for making R more accessible to non-English audiences? If so, how? For example, making profiles easier, allowing multilingual pkgdown sites, etc.

Yeah, that's a good question. I'd say we don't have anything concrete planned right now, but it's something I would love us to do more of. You know, I've put a bit of time into potools, some contributions to the potools package and docs to make that easier. There's a little bit, a tiny amount in pkgdown, so at least you can translate the various headings and stuff.

I think there's a big question about what's the best way to, like, pkgdown I kind of don't think should be multilingual in the sense that you shouldn't be doing this in pkgdown, you should be doing this in the documentation and vignettes. So the question is really how do you make multilingual documentation and how do you make multilingual vignettes? And how do you do that, what's the right framework for doing that so you can easily keep the translations up to date with whatever the main documentation is written in?

And how do you advertise what language each file is written in? How do you make sure people get the documentation that is closest to what they want? How does automated translation play into this all? Is it possible to automate like 90% of this and then have a smaller team of people just proofreading and making fixes? Is that more or less rewarding to people?

And then I think there's just a lot of community infrastructure questions, like how do you find the people and encourage them and help them form a community? How do you make sure the stuff they're providing you is good even when you can't understand the language yourself? I have many, many, many more questions than answers. Love to think about that more, particularly given the success of the translations of *R for Data Science*. How can we kind of continue to push those further into the documentation and the experience of doing data science when you're not a native English speaker?

Yeah, it's an interesting idea. It would be nice to see more. I don't know. I don't have any idea what answers might be, but figuring that out would be great.

You touched on AI a little bit, the auto translation and such. We had a couple of questions because, you know, that's the hot topic these days. The main one was, does Posit have any plans to train a code completion model or integrate any of the open source models like StarCoder into the RStudio IDE? That you can share.

Yeah, that I can share. So the answer to that is yes. I can't give much in the way of details, but we have a bunch of smaller experiments going on in terms of, you know, how can we do better code completion in the IDE? Can we create some more chat-like interface in the IDE? And can we or should we be training our own models that are specific to the R community or even specific to the tidyverse?

There's one thing that's in the shape to share publicly, which is, if I can find it. It's chat R. I don't even know. Let's see if I can—okay, let's see if I can find it. I can't find it, but there's a package called back in time.

Well, if you—

Yeah, but there's a package. Yeah, there's a package for chat R. I don't know if it's on. Release has been working on it. I mean, it should just—okay, yeah.

I will be sure to share that with the video and on R for DS if we track that down. I guess just to start wrapping up, Posit conference is coming up. Do you have any suggestions for first-time attendees? I guess everyone's technically a first-time attendee because it's the first Posit conf, but assuming that it's related to RStudio conf, others might not be first-time.

What would I say? Yeah, so I think we do our best to make it a really welcoming and friendly conference. So I think it's great. It is a great way to meet people, so I'd encourage you to talk to people, something that definitely does not come naturally to me.

But, you know, everyone at conf is working in a similar domain. It's a great way to just kind of hear about what interesting stuff people are working on and interested in and struggling with.

The other thing I think is, don't try and see too many talks. It's exhausting, and don't beat yourself up if you're not, you know, paying attention 100% for eight hours. It's fine to take breaks, and everything's going to be recorded later.

So I think a lot of it for me, the conference is about, you know, it's a mix of catching up with people, meeting new people. I'm not capable of paying attention during talks in a conference. So a lot of it for me is like, what are some ideas? What are these things I want to follow up with after the conference?

And I often skip out on talks and have a nap in the afternoon because being someone who works from home, I now can't survive a day without having a nap. Yeah. And that would be my biggest piece of advice: talk to people and take a nap.

I think that is really good advice for pretty much any conference, that stepping out is okay. You don't have to be on the whole time.

All right, and then let's get one more before that. Let's see. There's the R-Sprint coming up at Warwick in August. Do you have any thoughts on what people should work on at that?

That is a good question. I think I do. Yeah, I have had thoughts, and I have shared them with my team members who are going to tell them things that I think they should work on, but nothing that's top of my head right now. I mean, I think the main thing really, again, is just to meet people like you, start building a community of folks who can contribute and, you know, support each other along the way.

All right. So we have one from Trevin. Is there a good way to get good at testing? Is it something that you just practice at like other parts of code, or are there good resources for it?

I'm sure, like all of these things, that can't just be about practice. There's got to be some shortcuts, but I do not know what they are. I mean, yeah, I don't know.

I'd say I'm at the point where I can say, like, I think this is a good test, and I can probably explain why. But I'm not at the point where I can kind of identify particularly general principles that you can then apply to your own code.

Because there's some art to testing. I think a lot of the art of testing is trying to make sure you're focusing your effort on the things that are most likely to fail while at the same time not making your code too brittle to changes, so that when you do make a deliberate change, you don't want half your test suite to fail because it's all testing some incidental property. So yeah, I don't know.

And then I feel like while I've been working on rsconnect and renv, it's been interesting working on those packages for me because they just have a bunch of different kinds of constraints and different problems that's forced me to add new stuff to testthat to make testing easier. And that's making me think more about mocking and testing state-changing stuff. So yeah, I don't have any very well-formed thoughts there yet.

I think that's another kind of missing—maybe we'll get into that with the design guide—but it feels like there's a current hole. We've got plenty of information about the mechanics of testing, but not so much about the philosophy of writing good tests and useful tests and, yeah, making the whole thing work.

But that is also something I find, like when I go into a new package, a package that's new to me, I spend a lot of time getting the tests working more cleanly and faster and more reliably because without the tests, I mean, if I don't write a unit test, I'm not capable of writing correct code no matter how simple it is, apparently. So I don't know. Yeah, it's a gap. I don't know of any great resources, but it's something that's kind of in the back of my head a little bit.

I guess to expand on that a little bit, how much do you use `expect_snapshot()` versus something more specific?

A lot. I mean, I use `expect_snapshot()` a lot for testing error messages because typically with an error message, you want to check not just that the error occurred, but it actually gives some actionable insight. And the best errors, I think, give you as much context as possible. And that means in the error message, you're interweaving code, you know, static text and stuff that the user supplied.

And that just needs testing to make sure you're generating useful sentences. And snapshot tests, I think, have been transformative for us for that, that now we are testing that code and that forces—you know, you look at it, and then also it gets reviewed and someone else looks at it. Really, really, really useful.

Okay, great. And I think to close things out, we had a question of, do you have a recommended summer cocktail?

Recommended summer cocktail? What I'll say, like summer cocktails, I really like a mint julep for the summer. And rather than using fresh mint, which, since we don't have mint growing in our garden, goes bad in, it seems like, three days, I like to make a mint simple syrup, which you do by blanching the mint leaves in boiling water and then putting them in ice because that breaks down the enzyme that turns chlorophyll from green to brown, which you want if you don't want horrible-looking syrup in several days. And then blending it with sugar and water to make a simple syrup.

And a mint julep is just bourbon and mint served over crushed ice. And I think that's a really refreshing cocktail for a hot summer's day.

All right. Well, I think that is a good place for us to wrap up. So thank you very much.

If you are catching this on YouTube, come join us at rfordatascience.io/join. That'll take you to our Slack. And we have many book clubs running, several of them by Hadley and then also several other books. So I hope to see everyone there. And again, thank you so much, Hadley.

Yeah, thanks everyone. Great to see you today.

Okay, bye.
