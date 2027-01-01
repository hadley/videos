# Episode 2

## Creating a reprex for R CMD check errors

**Interviewer:** Reproducible examples in the reprex package make it easier to ask for help. Do you have any tips for how to create a reproducible example for something like an error with devtools checks? It’s a little tougher.

![Wickham appears on camera, seated in front of bookshelves and framed pictures.](images/00072.jpg)

Hadley Wickham during a question about reproducible examples.

**Hadley:** In those cases where there's some error in `R CMD check` that I can't figure out, I will progressively delete parts of the package to try and figure out exactly where it's coming from. I think that's useful. A lot of the time, if you do that, you'll eventually figure out what is causing the problem anyway, and you might eliminate the need for a reprex because you figured it out yourself.

That's the reductive approach. The other approach is to, depending on the problem, start from scratch with usethis and use usethis to create a little package that illustrates the problem. Typically that tends to be more of a workflow-y question, like, “Why doesn't this thing work?” Because if you've got some package that's failing `R CMD check`, you don't know exactly what the problem was. But that's a pretty good approach too.

## From personal tools to package authoring workflows

**Interviewer:** Great. Speaking of workflows, we have a series of questions here that are workflow-related, and the first is from Maya Gans, asking, how do you decide when something should go from some personal tools that you use into an actual package?

**Hadley:** I don't really have any of my own code, so pretty much anything goes into a package pretty quickly. It doesn't always get exported or documented particularly quickly, but often it goes through some kind of process of fairly heavy usage internally in the tidyverse team before we publish it too widely.

I think a fairly good example of that is the PR functions in usethis, which have existed for a while, but we didn't talk about them that much and used them a bunch internally. I think now they're at the point where we're like, we'll start to advertise them more widely. Although, I guess half of the PR stuff is broadly useful because it helps you make PRs. The other half is a bit more specialized because it helps you handle PRs coming in, which is obviously a rarer situation.

**Interviewer:** That makes sense. On that note, what is your personal workflow for package authoring? Do you start with a function, with a test, with a vignette? Does it match the workflow that's currently in the book?

**Hadley:** Yeah, it's pretty close. Normally I don't know exactly what I'm doing. I have a vague sense of what the goal is, but I don't know how that's going to become concrete. I think test-driven development doesn't work for most of the cases that I'm working on because I don't know what the correct behavior is.

But often if I'm trying to fix a bug, the first thing I'll always do is make a reprex and then make that reprex as small as possible so I can iterate quickly to find out what the root cause is. Jenny talked about this in her keynote last year, that it turns out I'm very consistent with the wording I use when I reduce someone's reprex to make it smaller. She did a little analysis where she found all of the cases where I said, like, “somewhat more minimal reprex,” and then compared the lines before and after.

Once I've got that reprex, I will sometimes turn it into a test then and there, but often that won't happen until later because I want to understand what precisely the root cause of the problem is. Because then that will help me create the test that narrows in on exactly the problem rather than testing something a little broader or not immediately related.

For new stuff it's a lot of coding; the tests come fairly late. For bugs, always a reprex, and then sometimes I'll turn that into a test, but most of the time I'll figure out what the problem is and then make the test.

**Interviewer:** Great. That leads really well into this question from Tony. What do you do with any intermediate code when you are testing and developing a function? Do you do all that in the console? Do you put it into untitled number 2470?

**Hadley:** Normally when I'm working on a package I have a bunch of untitled tabs open where I'll do that kind of stuff, that contain the reprex that I'm currently working on and little snippets of the answer. Then every now and then I go through and close them all and delete them.

Anything in an untitled feels pretty ephemeral to me. I've had a few situations in the past, because the other thing I'll do is, if someone asks me a question, whatever RStudio project I have open, I open an untitled up in that. Then I'll forget to save the file, and then like three months later I'll have a very strong memory of solving this problem, and I know it's an untitled in some project that I've had open in the last three months, but I can never find it again. I've been trying to get better at saving those on a desktop or somewhere at least that I can find them again.

**Interviewer:** That's very heartening to hear, I'm sure, because many of us have those untitleds ghosting—where the heck, where was that?

## How hex stickers spread through the R community

**Interviewer:** In a different direction, Maya was asking, do you know how the whole hex sticker thing started with R packages?

![Several hexagonal designs are visible on the wall behind Wickham, including one labeled ggplot2.](images/00472.jpg)

The discussion turns to R package hex stickers.

**Hadley:** I remember seeing it—there's this Hexbin site which defines the sticker spec, which was done by, I feel like, a Max someone. Let's see if I can find this on the Google. Yeah, Max Ogden, I guess, did this around 2015, and I do not remember how I came across it. Maybe it was at an O'Reilly conference or something similar.

I thought it was a cool idea, so I copied it for a bunch of—this is pre-tidyverse—but a bunch of packages that are now in the tidyverse. Other programming communities have some things that have hex stickers as well, but there's no other programming community where it's almost like the cost of doing business. If your package doesn't have a hex sticker in the R community, it's not a real package.

Something about it, I think, resonated with the R community, and it exploded. I love that it's a little place for people to have fun and show off some of the creativity outside of programming that people have.

## Using a private package for conditional functionality

**Interviewer:** Definitely agree. We have a fairly specific question, but I think it could be generally useful. Corrado Lanera has a package that they want to make available on GitHub because they think it's generally useful, but it has enhanced functionality for their team when they have a private package installed. What would you do in the `DESCRIPTION` in that case to minimize complaints from `R CMD check` and from people trying to install the package?

**Hadley:** In that case, I don't know if I feel comfortable giving this advice in semi-public, but if you want your package to go on CRAN and it provides conditional functionality if some non-CRAN package is installed, I would effectively make it a suggested package but not declare it as a suggested package, and then use some tricks so that `R CMD check` didn't notice that you were using that package in your package, so it didn't cause any warnings.

If you do that, I think that it's fine as long as you accept the risk that if that ever causes problems, CRAN will be extremely pissed off at you. If you did that, I'd also want to make sure you have very carefully checked that and make sure you've got some GitHub Actions continuous integration stuff set up so that you find out any problems before they affect anyone else and you can fix it pretty quickly.

**Interviewer:** That makes sense. I think they were saying that even without putting it on CRAN, they want to be able to take advantage of all the testing infrastructure that there is.

**Hadley:** Yeah, I think that's fine. If it's on GitHub, then you can make it a suggested package, and then make sure that you can use `if` in your examples, tests, and vignettes. You have to make sure that the package is installed before running anything that depends on it. In tests that's pretty easy because you can use `skip_if_not_installed()`.

## Imports, namespacing, and internal package data

**Interviewer:** Somewhat on a related note, Jake Riley asked: When you use a function from another package, you can explicitly namespace that function, you can use `importFrom`, or you can import the entire package. You have some notes in the R Packages book about how to make that decision. Do you have a standard that you follow of when you import from versus when you import versus when you namespace?

**Hadley:** Import is the easy one because there are very few cases in which we do that. In general, as soon as you import more than one package, you're exposing yourself to some future risk that your package will break if either of those two packages introduce a function that's duplicated across them. I would never do that with someone else's packages because it's a very easy way for someone else's innocuous change to break your package in an annoying way.

As a general rule, the only package we import routinely is rlang, because we use that in a bunch of places now because there's a bunch of little improvements for things that lets us work a little bit more efficiently. We've accepted that that's a dependency of everything we do, so in most cases, as long as it's not the first package you're installing, rlang is a free dependency. It gives us enough benefit that we think it's worth the cost of doing that, and rlang itself has no dependencies.

That's import. We only ever import rlang. If you look around, you'll probably find a few exceptions. I think they're mostly historical these days and we're trying to gradually move away from it.

Then the distinction is between using `::` and `@importFrom`. Generally, I almost always start with `::` and then switch to `@importFrom` when that becomes annoying, like when it starts to become hard to read the code because there's so much namespacing going on.

The other place where you have to `@importFrom` something is if you are providing a method for a generic in another package. You have to import the generic so the roxygen machinery and the namespace machinery can find that information about the generic so the method can be registered correctly. I think that's the place where we mostly use `@importFrom` in tidyverse packages.

That said, we don't write many packages that use dplyr and ggplot2 extensively, and so I suspect if I was doing that I would be tempted to `@importFrom` a bunch of standard dplyr functions, like import `group_by`, `summarise`, `mutate`, `filter`, blah blah blah, and then gradually build that out over time.

**Interviewer:** That makes sense. Then Jake had a separate question, but very related. When you want to reference exported data from within the same package where that data is exported, such as in a default value or within a function, what should you do so that it works when the package isn't `library`ed? Do you namespace it?

**Hadley:** You're better off not doing that. I think if you have data that you want to use as a default value, you shouldn't put it in the data directory but instead make it the internal data which goes in `sysdata.rdb`, I think. Then you could explicitly export that if you wanted.

If you look at the source code for `::`, you see it calls this function called `getExportedValue`, and if you look at `getExportedValue` you'll see it has a separate branch for data. Data works a little bit differently to every other exported object in the package, which is why it behaves a little differently.

This is, I think, partly a historical artifact of the way that the lazy loading works, so that if a package provides a large data set, that data set is never introduced into memory until you refer to it for the first time. That machinery interacts in awkward ways if you want to use it as an argument or something, so we generally do not do that. Either data is for examples or, if it's some data that's used for computation, I wouldn't put that in the data directory.

There's a little bit on that in R Packages, I think. Or if you use `use_data()`, it's `internal = TRUE`.

## Naming conventions and choosing function names

**Interviewer:** Tony asked: Why does roxygen use camel case while pretty much everything else you do uses snake case? I think ggproto objects also use camel case, and in general do you have an internal rule of when it's snake case, when it's camel case? Or is it just—

**Hadley:** Roxygen2, I think that was an artifact. The original author of roxygen2 was Peter Danenberg, who did it as a Google Summer of Code, I don't know, 10-plus years ago. He used camel case and it's not worth the effort to change that, and it somehow feels fine to me, probably because I'm so used to it that it doesn't even occur to me.

Similarly for ggproto, it's stuff like that, very old stuff. I think if I write R6, R6 class names or ggproto class names would normally use upper camel case, and then it feels natural to use lower camel case for the methods. I don't know if we're particularly consistent about that, and generally we don't expose those objects to the outside world, so it doesn't matter so much. But I think our rule would be anything new, snake case.

**Interviewer:** That makes sense. I guess this is related. There's the famous quote from Phil Karlton that there are two hard problems in computer science: cache invalidation and naming things.

You recently went through a big renaming process for `spread` and `gather` in tidyr. Do you have any tips for how to name things? In general, your function names tend to make sense, and so are there any rules you use to get there?

**Hadley:** That's really tough, and I think you have to accept that you're going to make mistakes along the way. One thing we've started to do now is hold our best names back because often we'll realize it's not just the name of the function but the interface of the function that's wrong, and so we need to do a whole new function. Then if you've already used your best names, the second iteration, the second attempt, which is going to be better, has to have inferior names.

Otherwise it's mostly brainstorming and using the thesaurus a bunch. I think one other thing that worked out really nicely was the naming of dplyr `relocate`. Let's see if I can find the issue. Yeah, I think this is it. I'll put it in the chat.

The goal was to come up with a new verb in dplyr that let you move columns around. The initial proposal was `move`, but `move` is a four-letter word, a pretty general word, and it feels like this is a pretty specific use case, so `move` wasn't that great. There were a bunch of suggestions like `reorder`, `graft`, `transplant`, `revamp`, `reorganize`, `reshuffle`.

Then I said, well, it needs to feel like `select` and `rename` because it's very much in the same family as those functions, which is ideally like five to seven letters, two syllables, and start with a letter in the latter part of the alphabet. Then I guess I came up with `rotate` there, and then it wasn't until sometime later `relocate` occurred to me. I was like, oh, this is perfect. It's about the right number of syllables; if you see `select`, `rename`, and `relocate` together, they all look like they belong.

But that's an example of a very high-stakes kind of function. Adding a new verb to dplyr is a big deal. We always spend a bunch of time on it.

The other thing with dplyr is the dplyr verbs don't have a common prefix, for better or worse, which means we need to be a little bit more careful about clashes with other packages or other base functions. In other packages it feels a little lower stakes because you've got this kind of prefix on the start which implicitly scopes it so all the things hang together.

But it's tough. I sometimes think if I ever get sick of R programming I'll become a naming consultant and help people come up with names for new products because that seems like a fun job. And there's like five people in the world who are really good at it and earn a huge amount of money to come up with names of new washing detergents and stuff, so it seems like a really fun job.

## Package maintenance and preventing orphaned packages

**Interviewer:** It does. Now we have several questions that are about working in open source. To start it off, Maya asked, when you release a package, how much does the obligation of maintaining that package factor into your work?

**Hadley:** I'd say it's a little different. I'd say not at all anymore for me because if I get sick of it I can make someone on my team look after it instead, which obviously doesn't generalize particularly well. But I think in general that's something that I worry about a lot less than I used to because I'm now really well resourced through RStudio and we've got plenty of people to work on this stuff.

![Wickham smiles on camera, seated with one arm across his body.](images/01510.jpg)

Wickham discusses the obligation to maintain packages.

The packages that I think about this the most with are old packages that we don't work on anymore but continue to keep alive on CRAN. If a package is dormant, if you're not making changes to it, just doing enough fixes to keep it on CRAN so that people can keep using it is not a lot of work. The reshape and reshape2 packages, I have to put in a couple of hours of work every couple of years just to fix any new `R CMD check` notes that come up, and I will be obligated to those until I die. It doesn't feel to me like it's a huge obligation.

Again, it's tough for me to give that answer because I'm developing packages all the time. With reshape, reshape is the worst because it was written so long ago, it doesn't use any of the tools that I'm familiar with anymore. I think reshape2 is well before devtools, well before roxygen. I don't think it uses testthat.

When something goes wrong, I have to bring back all of this stuff that I've forgotten about how it works. Then when I make a change, I'm very nervous I'll break something because there aren't any tests. But again, those packages are still used by enough people, it's worth putting the time into it.

It doesn't factor into my decisions at all, but probably should factor into yours. But I'm the wrong person to ask. [Unclear.]

**Interviewer:** That's fair enough. You might not be the best person for this either, but we got into a whole conversation along these lines last night, and Asma asks, what can we do to help ensure the longevity of a package if something arises with the maintainer? What steps have you seen that led to success in that regard? What should we do to keep packages we like from being orphaned? And then that led into, is open source sustainable long-term and what makes it sustainable?

**Hadley:** I think the orphan status is a good fallback. A package will get orphaned if it is used by other packages and the maintainer doesn't respond to requests for feedback. When a package is orphaned, that means anyone can potentially take it over.

Ideally you want to do this with the blessing of the original maintainer, but if they don't respond—and in some cases that might be because they're dead—this gives us a community out to rescue packages. I think we as a team have done that a couple of times. There have been packages that people moved away from the R community and we've taken over the maintenance of them because they're important and it's good to keep that alive.

That's also part of the idea of this r-lib organization that we have on GitHub. It's particularly important for the tidyverse packages because they're used by so many people that ideally, before we take a dependency on an important external package, if it's really important, I would generally reach out to the maintainer and say, I want right of first refusal. If you get sick of maintaining this package, please reach out to us first so that we can take it over if needed.

There's a few packages in r-lib maintained by other people, and any package in r-lib is a guarantee that someone on my team will take it over if the original maintainer ever gets sick of it. That's how we think about it. I think we have a slightly longer view because we're paid to do this, which is much more sustainable, and so we want to make sure that all of the things that we depend on are going to be around in 10 years' time so our code can keep on working.

But often before it gets to that point, in many cases people just need a hand. There's a lot of people who are not expert R package maintainers and they have problems on CRAN and they've got no idea what to do, and they've got a bunch of other stuff going on in their lives, so it never gets to the top of their priority list. Often just an email saying, “Hey, is there anything we can do to help?” or doing a pull request which fixes the problems seems to be very much appreciated and keeps things ticking along without any problems.

I think one thing we probably should try and address with CRAN/R Core is currently the way that you declare someone as a maintainer of the package is to give them the creator role in the `DESCRIPTION` file. That's a little awkward when someone else takes over maintainership from the original maintainer. How do you recognize that?

I think one thing we did in magrittr, where this is a case of a package that was maintained by someone who's now moved away from the R community by and large, and Lionel's become the maintainer. We tried to recognize that with a comment so we can make it very clear that Stefan was the original author and creator, even though someone else is the maintainer now.

## Working with the CRAN team

**Interviewer:** Makes sense. That leads into—I don't know if you can answer a question like this, but why is the CRAN team so small?

It's so important. Is that by design, or is it that nobody wants to do the job, it's thankless, or what can we do to make their work easier? Because we need CRAN.

**Hadley:** I think unfortunately there's not much anyone can do about it. It's a small team who've been doing this for a long time and have very strong opinions about how things should work, and by and large they keep CRAN itself. There's very little you can do.

I think the most important thing you can do is never respond to an email from CRAN, like never get into an argument with them, because it sucks up everyone's time. You're better off treating it like, if you're familiar with the paper review process, you have to treat it like a paper review. There's no point arguing with them; you have to accept their comments and make the changes and then move on with your life. Getting into a long email thread with them sucks up their time, makes them unhappy, and will make you unhappy as well.

## Diversity in R package development

**Interviewer:** Makes sense. The R community is already relatively good compared to a lot of other programming languages when it comes to diversity, equity, and inclusion. But do you have any perspectives on how we can bring more DEI to R development?

**Hadley:** I think the two areas of concern to me are, when you look at the R community, I think the thing that the R community is doing really well right now is particularly gender diversity amongst R users. I think the weakness is when you start looking at R package developers. I think that's starting to change a little bit, but it's still early days. It's still overwhelmingly white dudes.

I think particularly racial diversity now is something that's more top of mind to me because I think R-Ladies has been so tremendously, incredibly successful. I think that as that group of people mature, they will naturally start writing more packages. It's certainly not something that we just ignore, but I think that feels like that is all moving in a very positive direction, where it's not so clear, the racial diversity of R users and R contributors.

I don't really know what the answers are there, and I'm trying to figure that out myself: what more I can do, what my team can do, what RStudio can do generally.

## Package scope and saying no to issues

**Interviewer:** This question's a little bit out of place in this group, but maybe a little lighter note. Maya asked, how do you decide the scope of a package and when to split a package into multiple packages?

**Hadley:** I don't know. It feels to me like this is something I cannot articulate very well, but it's something like there needs to be some core idea at the heart of everything that's related together, and understanding what that core idea is changes over time. Like peeling back layers of the onion, it takes a while to figure out what the core idea is.

I think you know it, some kind of sense, some weird sense to me, like, do these things hang together? Can you explain relatively concisely what is the commonality across all of these functions? Sometimes you put functions in a package because it seems like the best place and it doesn't quite fit, and sometimes later on you realize, oh, they don't fit because they should be in this package, or you need to change this to make them fit together.

But I think striving for that cohesiveness and this shared vision makes a package easier to understand because it's not just a conglomeration of random things. It's things that are related in some way.

I think one of the most rewarding but hardest parts of my job is figuring out names for things that we don't have names for. Once you've got a name for a concept, it's much easier to talk about it and think about it. But until you get to that point, it's very difficult.

Part of creating a package is making that nebulous idea concrete, and you have to accept you'll get it wrong and occasionally get to the breaking point where it feels like it's going to be less work in the long run to break the package apart and clarify the various pieces than leave them as they are.

**Interviewer:** That makes sense. On a related note, Maya also was asking, how do you triage issues, including especially making the call that something's out of scope for a package? Do you have any advice on how to say no?

**Hadley:** I think the challenge of saying no is primarily psychological. You need to figure out how do you increase your level of comfort telling people no, and the degree of difficulty on that is very much like, are you a people pleaser or not? That's a bunch of personality characteristics. For better or worse, by and large I don't care that much about what people think, so it's relatively easy for me.

But I think the thing that has been helpful is accepting anything, it's always more work. This is where the maintenance burden of a package comes in. When you start adding things, particularly if those things are not related to the core purpose of that package, it gets harder to maintain them and harder to keep them working. Some things, over time, you get a sense of, you're opening the door to a huge amount of future work, and it's better to say no now rather than to let that drag out over multiple years.

I think in general, some of the other techniques I use are, it's better to say no now than in six months' time or a year's time. A quick no is not as good as a yes, but it is a lot better than a no that takes multiple years to arrive.

I think you also need to think of issues as not precious. They're not like your babies. If something really is a problem and you close an issue too soon, someone else will file an issue about that same thing. Sometimes it's that repeated message that many people are experiencing the same problem that has to trigger you that this is something that you should think about.

I think finally, spending some time to write an empathetic and polite no is useful. Once you've got that no, then you can recycle it in multiple places. I've got two: one that's acknowledging, yes, this is a bug, I'm really sorry it breaks your code, but we're going to make the call not to fix it because the cost of it is too high relative to the benefit. That sucks, but this issue is still indexed in Google, and if other people find it, they can upvote it and maybe it'll get to the point where we believe it's worthwhile.

And then the other one is, sorry, it's a great idea, totally nothing wrong with the idea, but one of the things we really believe in is that good software development is about focus and keeping things concise and contained, and so we unfortunately have to say no to your idea.

Most ideas, most things, we do say no to. So there's an unfortunate asymmetry in that most of what I have to tell people about their issues is no, no, we don't want this new feature. That's, I think, part of being a software developer, software maintainer.

![Wickham speaks on camera from the same room.](images/02550.jpg)

Saying no to proposed features.

**Interviewer:** Related to that, in the chat, Jake asked, do you have an opinion on the new discussions on GitHub?

**Hadley:** We have not looked into them yet.

I think the two reasons for my hesitation are, firstly, we want an organization-wide discussion. A lot of packages are small enough that having an individual discussion forum is like, no one will ever read them. It's too small. It would be much better to have a tidyverse-wide discussion forum.

And then the second concern is, it's another venue. It's like another place for us to monitor and help people learn how to use it effectively, and for us to learn how to use it effectively. I think we'll see how that plays out a little longer.

It's nice in that it has some mix of Stack Overflow-y plus discussion-y type things, so questions can be answered and have an official answer, and then things that are pure discussions you can discuss along the way. But I think we're adopting a wait-and-see approach right now.

## Why testthat 3 uses an edition

**Interviewer:** That makes sense. This year you released testthat version 3, which introduced the concept of an edition. How did you decide to do that rather than releasing it as a new package like ggplot2 or Jenny Bryan's googlesheets4?

**Hadley:** Because so much of it is the same. The third edition of testthat is, I don't know, 95% the same as the previous version, and it's not a fundamental rethinking. It's not like all of the function names have changed or there's some different organizing principle. It's more like a shrinking of the API to say there's a bunch of stuff that we now regret and we think you shouldn't use.

We can't just deprecate that for everyone because there's 5,000-odd packages using testthat today, and we don't want to break thousands of people's code. The edition seemed like a nice compromise: you can opt into the new behavior if you want to, otherwise you stay with the old behavior, and that is overall less maintenance burden than having two separate packages because there's so much in common between the two. And then there's a few places in testthat that have an `if` statement, like if it's third edition, do this; if it's second edition, do something else.

## Finding collaborators and structuring the tidyverse team

**Interviewer:** Fair enough. Maya asked, do you have any tips for how to get people to collaborate with you on an open source project? And this might be another one of these where you can't answer because you're in a fairly unique position.

**Hadley:** There's a really good book about this, *Working in Public*. Let me put the link in the chat. *Working in Public* by Nadia Eghbal, which I'd highly recommend reading because not every open source project is fundamentally about collaboration with multiple people, and indeed I think the majority of open source projects are not. If you spend all your time trying to get people to collaborate with you, it's going to be ultimately frustrating because it's very difficult to find those people.

Again, now, the way I find collaborators is to hire them. But even hiring people is really difficult. I think you have to think about it as building a relationship. And you have to accept that there's not that many people out there with the right combination of skills and the kind of personality that will fit well with yours.

I think the main thing is to appreciate that that's really difficult, and don't be taken aback if it takes a long time or you find it very difficult.

**Interviewer:** On the other side of that coin, John Leslie asked, how does the tidyverse team structure work for package development? How do you divvy up what to do on a package as a team? How do you run a team on package development?

**Hadley:** It's built around the principle that it's very difficult to collaborate with other people. In most cases, most packages have someone who is primarily responsible for it. I think at the same time, we try and avoid—it's not your package. The package is collectively owned, so that if someone criticizes the package, you don't need to feel personally attacked, and anyone in the tidyverse is potentially free to contribute to it.

But by and large, Thomas looks after ggplot2, Romain looks after dplyr, Gábor looks after a lot of the package development infrastructure. Most packages have an owner, and while other members of the team will stop in and do PRs from time to time, by and large, one package is owned by one person who drives probably 90% of the development, because having multiple people working on this thing at the same time introduces all of these coordination costs.

I think that by and large is a strength because we can work independently, we have these kind of loose guidelines that keep everything consistent. But on the downside, we're not very good at tackling projects that are big enough that multiple people need to be working on them simultaneously. That is not something I think we're particularly good at as a team, and something hopefully we'll try and get better at in the future.

## The base R pipe and the future of magrittr

**Interviewer:** I think we have a few more minutes, so we've got some questions from the chat. We've got two different questions about this: how do you feel about the base R pipe, and how do you think it will impact magrittr?

**Hadley:** I think the fact that there is a base R pipe now is a tremendous compliment, that R Core has recognized that this thing really is useful and they want to adopt it. And this is not something that happened in isolation. There were a lot of discussions behind the scenes with me and Jim and Lionel in particular and R Core to work out the details. I think overall it's a great thing, and I think in the long run it's going to eliminate the need for magrittr in 90% of cases.

How are we going to roll that transition out? I don't have a good sense of yet, because I think we want to move towards the base pipe because it's better to have one thing that everyone uses than a whole variety of slightly different things. Part of the reason for magrittr 2 is that the magrittr pipe now works much more similarly to the base pipe. It's not exactly the same, but the places where the cases are different are now much smaller.

And then we need to figure out how we're going to slowly convert our packages to use the pipe. The challenge is that we have this promise in the tidyverse that all tidyverse packages work on the current and last five versions of R, so that means we can't depend on the pipe right away because if you use the pipe in older versions of R, it's obviously not going to work. We have to figure out some way of breaking that deadlock so we can switch our packages to use the pipe sooner than in five years' time.

## When to submit a package to CRAN

**Interviewer:** Again, this might be one where you're out of the mindset to be able to answer it, but do you have any advice on when to submit a package to CRAN rather than just keeping it on GitHub?

**Hadley:** I think if you care about a package, you should submit it to CRAN. It can be painful, I don't want to conceal that, but the vast majority of packages, most of the time, it is very painless, particularly if you follow the advice in *R Packages*. I think there's some stuff that we haven't written up yet, and it's a little tricky because it's in flux, the initial submission always, but us internally now, our success rate for getting a package on CRAN on the first attempt is probably 90%, 95%.

![In the same room, Wickham speaks to the camera while describing his team's high first-attempt submission success rate.](images/03156.jpg)

Wickham discusses submitting packages to CRAN.

It's absolutely possible that you can have a really negative experience when submitting to CRAN, but that is thankfully pretty unusual, so I don't think that should weigh against you. And you can avoid most of the negative times by never getting into an email back-and-forth with CRAN. If they ask you to do something and it doesn't make sense to you or you don't understand, ask on a mailing list, ask on RStudio Community, ask on Twitter, find some other way to get the answer rather than going back and forth with them.

For pretty much every problem that you've experienced, someone else has experienced it already and worked out the right thing to do, and it's a matter of finding that person and getting their help so your package can go through smoothly.

**Interviewer:** I think that's going to have to do it. We're going to have to wait for the blog post for the thought process on relicensing all the tidyverse packages because I think that will take more than a minute to answer. I want to thank you very much. This has been great, and thank you for being here.

**Hadley:** Cool. Thanks again for having me.

**Interviewer:** Thank you. Bye.

**Hadley:** Bye.
