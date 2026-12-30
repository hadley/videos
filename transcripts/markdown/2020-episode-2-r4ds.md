# Episode 2

Well, welcome. Again today we're talking to Hadley Wickham, author of many of the books that we are reading in our book clubs, and of the tidyverse, and just a great guy who makes the R community a lot of what it is, or helps make it what it is. So thank you for being here.

So a lot of our questions today are around package authoring because that is the latest book that our first cohort has read, but we also have clubs for R for DS and for Advanced R going now. It's just been ballooning, and it's really exciting. So questions may go, you know, kind of all over the R programming world.

All right, so up first, Jake Riley asked: Reproducible examples in the reprex package make it easier to ask for help. Do you have any tips for how to create a reproducible example for something like an error with devtools checks or, you know, something like that? It's a little tougher.

I mean, in that case, the best thing you can do—in those cases where there's some error in `R CMD check` that I just can't figure out, I will just progressively delete parts of the package to try and figure out exactly where it's coming from. And I think that's useful. A lot of the times, if you do that, you'll eventually figure out what is causing the problem anyway, and so you might eliminate the need for a reprex because you figured it out yourself.

So that's kind of like the reductive approach. The other approach is to, depending on the problem, start from scratch with usethis and use usethis to create a little package that illustrates the problem. Typically that tends to be more of a workflow-y kind of question, like, “Why doesn't this thing work?” Because if you've got some package that's failing `R CMD check`, you don't know exactly what the problem was. But that's a pretty good approach too.

Okay, great. So speaking of workflows, we have a series of questions here that are kind of workflow-related, and the first is from Maya Gans, asking, how do you decide when something should go from just some personal tools that you use into an actual package?

I mean, I don't really have any of my own code, so pretty much anything goes into a package pretty quickly. It doesn't always get exported or documented particularly quickly, but often it goes through some kind of process of fairly heavy usage internally in the tidyverse team before we kind of publish it too widely.

So I think a fairly good example of that is the PR functions in usethis, which have kind of existed for a while, but we didn't really talk about them that much and just used them a bunch internally. And I think now they're kind of at the point where we're like, we'll start to advertise them more widely. Although, I guess half of the PR stuff is broadly useful because it helps you make PRs. The other half is a bit more specialized because it helps you handle PRs coming in, which is obviously a rarer situation.

That makes sense. And on that note, what is your personal workflow for package authoring? Do you start with a function, with a test, with a vignette? Does it match the workflow that's currently in the book?

Yeah, it's pretty close. I mean, normally I don't know exactly what I'm doing. I have sort of a vague sense of what the goal is, but I don't know how that's going to become concrete. I think test-driven development doesn't work for most of the cases that I'm working on because I don't know what the correct behavior is.

But often if I'm trying to fix a bug, the first thing I'll always do is make a reprex and then make that reprex as small as possible so I can kind of iterate quickly to find out what the root cause is. Jenny talked about this in her keynote a little bit last year, that it turns out I'm very consistent with the wording I use when I reduce someone's reprex to make it smaller. So she did a little analysis where she found all of the cases where I said, like, “somewhat more minimal reprex,” and then compared the lines before and after.

So once I've got that reprex, I will sometimes turn it into a test then and there, but often that won't happen until later because I want to understand what precisely the root cause of the problem is. Because then that will help me create the test that narrows in on exactly the problem rather than testing something a little broader or not immediately related.

So for new stuff it's a lot of coding; the tests come fairly late. For bugs, always a reprex, and then sometimes I'll turn that into a test, but most of the time I'll figure out what the problem is and then make the test.

Great. And that actually leads really well into this question from Tony. What do you do with any intermediate code when you are testing and developing a function? Do you do all that in the console? Do you put it into, you know, untitled number 2470?

Yeah. So normally when I'm working on a package I have a bunch of untitled tabs open where I'll do that kind of stuff, that contain the reprex that I'm currently working on and little snippets of the answer. And then every now and then I just go through and close them all and delete them.

So anything in an untitled feels pretty ephemeral to me. I've had a few situations in the past, because the other thing I'll do is, if someone asks me a question, whatever RStudio project I have open, I just open an untitled up in that. And then I'll forget to save the file, and then like three months later I'll have a very strong memory of solving this problem, and I know it's an untitled in some project that I've had open in the last three months, but I can never find it again. So I've been trying to get better at just saving those on a desktop or somewhere at least that I can find them again.

That's very heartening to hear, I'm sure, because many of us have those untitleds ghosting—just, where the heck, where was that?

In a different direction, Maya was asking, do you know how the whole hex sticker thing started with R packages?

So I remember seeing it—there's this Hexbin site which defines the sticker spec, which was done by some, I feel like a Max someone. Let's see if I can find this on the Google. Yeah, Max Ogden, I guess, kind of did this around 2015, and I do not remember how I came across it. Maybe it was at an O'Reilly conference or something similar.

And I just thought it was a cool idea, so I copied it for a bunch of—oh, this is pre-tidyverse—but a bunch of packages that are now in the tidyverse. Other programming communities have some things that have hex stickers as well, but there's no other programming community that it's almost like the cost of doing business. If your package doesn't have a hex sticker in the R community, it's not a real package.

So just something about it I think really resonated with the R community, and it just kind of exploded. And I love that it's just a little place for people to have fun and kind of show off some of the creativity outside of programming that people have.

Definitely agree. All right, so now we have a fairly specific question, but I think it could be generally useful. So Corrado Lanera has a package that they want to make available on GitHub because they think it's generally useful, but it has enhanced functionality for their team when they use a private package, when they have that package installed. So what would you do in the `DESCRIPTION` in that case to minimize complaints from `R CMD check` and from people trying to install the package?

In that case, I don't know if I feel comfortable giving this advice in semi-public, but in that case, if you want your package to go on CRAN and it provides conditional functionality if some non-CRAN package is installed, I would just effectively make it a suggested package but not actually declare it as a suggested package, and then use some tricks so that `R CMD check` didn't notice that you were actually using that package in your package, so it didn't cause any warnings.

And then accept, if you do that, I think that it's fine to do that as long as you accept the risk that if that ever causes problems, CRAN will be extremely pissed off at you. So if you did that, I'd also want to make sure you have very carefully checked that and make sure you've got some GitHub Actions continuous integration stuff set up so that you find out any problems before they affect anyone else and you can fix it pretty quickly.

Okay, that makes sense. I think they were saying that even without putting it on CRAN, they just want to be able to take advantage of all the testing infrastructure that there is.

Yeah, I think that's fine. If it's just on GitHub, then you can make it a suggested package, and then you just make sure that you can use, like, `if` in your examples, tests, and vignettes. You just have to make sure that the package is installed before running anything that depends on it. And in tests that's pretty easy because you can just use `skip_if_not_installed()`.

Right. Okay. Somewhat on a related note, Jake Riley asked: So when you use a function from another package, you can explicitly namespace that function, you can use `importFrom`, or you can import the entire package. And you have some notes in the R Packages book about how to make that decision. Do you have a standard that you follow of when you import from versus when you import versus when you namespace?

So there's only a few—import is the easy one because there are very few cases in which we do that. And in general, as soon as you import more than one package, you're kind of exposing yourself to some future risk that your package will break if either of those two packages introduce a function that's duplicated across them. I would never do that with someone else's packages because it's a very easy way for someone else's innocuous change to break your package in an annoying way.

So as a general rule, the only package we import routinely is rlang, just because we use that in a bunch of places now because there's a bunch of little improvements for things that just lets us work a little bit more efficiently. And we've kind of accepted that that's basically a dependency of everything we do, so in most cases, as long as it's not the first package you're installing, rlang is kind of a free dependency. And it gives us enough benefit that we think it's worth the cost of doing that, and rlang itself has no dependencies.

So that's import. Basically we only ever import rlang. If you look around, you'll probably find a few exceptions. I think they're mostly historical these days and we're trying to gradually move away from it.

So then the distinction is between using `::` and `@importFrom`. Generally, I almost always start with `::` and then switch to `@importFrom` when that becomes annoying, like when it starts to become hard to read the code because there's so much namespacing going on.

The other place where you have to `@importFrom` something is if you are providing a method for a generic in another package. You have to import the generic so the roxygen machinery and the namespace machinery can find that kind of information about the generic so the method can be registered correctly. So I think that's the place where we mostly use `@importFrom` in tidyverse packages.

That said, we don't write many packages that use dplyr and ggplot2 extensively, and so I suspect if I was doing that I would be tempted to `@importFrom` a bunch of just standard dplyr functions, like import `group_by`, `summarise`, `mutate`, `filter`, blah blah blah, and then just gradually build that out over time.

That makes sense. And then Jake had a separate question, but very related. When you want to reference exported data from within the same package where that data is exported, such as in a default value or within a function, what should you do so that it works when the package isn't `library`ed? Do you namespace it?

You're better off not doing that. I think if you have data that you want to use as a default value, you shouldn't put it in the data directory but instead make it the internal data which goes in `sysdata.rdb`, I think. And then you could explicitly export that if you wanted.

Just because data, if you actually look at the source code of `::`—let's just put that out. If you look at the source code for `::`, you see it calls this function called `getExportedValue`, and if you look at `getExportedValue` you'll see it actually has a separate branch for data. So data kind of works a little bit differently to every other exported object in the package, which is why it behaves a little differently.

And this is, I think, partly a historical artifact of the way that the lazy loading works, so that if a package provides a large data set, that data set is never actually introduced into memory until you refer to it for the first time. And so that kind of machinery just interacts in awkward ways if you want to use it as an argument or something, so we generally do not do that. Either data is for examples or, if it's some data that's used for computation, I wouldn't put that in the data directory.

And there's a little bit on that in R Packages, I think. Or if you use `use_data()`, it's `internal = TRUE`.

Right, yeah. Okay. So Tony asked: Why does roxygen use camel case while pretty much everything else you do uses snake case? I think ggproto objects also use camel case, and in general do you have an internal rule of when it's snake case, when it's camel case? Or is it just—

I mean, roxygen2, I think that was just an artifact. The original author of roxygen2 was Peter Danenberg, who did it as a Google Summer of Code, I don't know, 10-plus years ago. And he used camel case and there's quite a few compound—it's just not really worth the effort to change that, and it somehow feels fine to me probably just because I'm so used to it that it doesn't even occur to me.

And yeah, similarly for ggproto, it's just stuff like that, very old stuff. I think a little bit like if I write R6, R6 class names or ggproto class names would normally use upper camel case, and then it kind of feels natural to use lower camel case for the methods. I don't know if we're particularly consistent about that, and generally we don't expose those objects to the outside world so it doesn't matter so much. But I think our rule would be anything new, snake case.

Okay, that makes sense. And I guess this is related. There's the famous quote from Phil Carlton that there are two hard problems in computer science: cache invalidation and naming things.

You recently went through a big renaming process for `spread` and `gather` in tidyr. Do you have any tips for how to name things? In general, your function names tend to make sense, and so is there any rules you use to get there?

That's just really, really tough, and I think you have to kind of accept that you're going to make mistakes along the way. One thing we've started to do a little bit now is kind of hold our best names back because often we'll realize it's not just the name of the function but the interface of the function that's wrong, and so we need to do a whole new function. And then if you've already used your best names, then the second iteration, the second attempt, which is going to be better, has to have inferior names.

Otherwise it's mostly just sort of brainstorming and using the thesaurus a bunch. I think one other thing that worked out really nicely was the naming of dplyr `relocate`. Let's see if I can find the issue. Yeah, I think this is it. I'll just put it in the chat.

So the goal was to come up with a new verb in dplyr that let you move columns around. The initial proposal was `move`, but `move` is a four-letter word, a pretty general word, and it feels like this is a pretty specific use case, so `move` wasn't that great. So there were a bunch of suggestions like `reorder`, `graft`, `transplant`, `revamp`, `reorganize`, `reshuffle`.

And so then I kind of said, well, it needs to kind of feel like `select` and `rename` because it's very much in the same family as those functions, which is ideally, you know, like five to seven letters, two syllables, and start with a letter in the latter part of the alphabet. And then I guess I came up with `rotate` there, and then it wasn't until sometime later `relocate` occurred to me. I was like, oh, this is perfect. It's about the right number of syllables; if you see `select`, `rename`, and `relocate` together, they all kind of look like they belong.

But that's an example of a very high-stakes kind of function. Adding a new verb to dplyr is kind of a big deal. We always spend a bunch of time on it.

And, you know, the other thing with dplyr is the dplyr verbs don't have a common prefix, for better or worse, which means we need to be a little bit more careful about clashes with other packages or other base functions. So in other packages it feels a little lower stakes because you've got this kind of prefix on the start which implicitly scopes it so all the things kind of hang together.

But yeah, it's tough. I sometimes think if I ever get sick of R programming I'll become a naming consultant and help people come up with names for new products because that seems like kind of a fun job. And there's like five people in the world who are really good at it and earn a huge amount of money to come up with names of new washing detergents and stuff, so it seems like a really fun job.

It does. All right, so now we have several questions that are kind of about working in open source. And so to start it off, Maya asked, when you release a package, how much does the obligation of maintaining that package factor into your work?

I'd say it's not so much—I mean, again, it's a little different. I'd say not at all anymore for me because if I get sick of it I can just make someone on my team look after it instead, which obviously doesn't generalize particularly well. But I think in general that's something that I worry about a lot less than I used to because, you know, I'm now really well resourced through RStudio and we've got plenty of people to work on this stuff.

The packages that I kind of think about this the most with are old packages that we basically don't work on anymore but continue to keep alive on CRAN. If a package is basically dormant, if you're not making changes to it, just doing enough fixes to keep it on CRAN so that people can keep using it is not a lot of work. So the reshape and reshape2 packages, you know, I have to put in a couple of hours of work every couple of years just to fix any new `R CMD check` notes that come up, and I am basically, you know, I will be obligated to those until I die, basically. So it doesn't feel to me like it's a huge obligation.

Again, you know, it's tough for me to kind of give that answer because I'm developing packages all the time. I mean, with reshape, reshape is the worst because it was written so long ago, it doesn't use any of the tools that I'm familiar with anymore. So I think reshape2 is well before devtools, well before roxygen. I don't think it uses testthat.

So when something goes wrong, I have to bring back all of this stuff that I've forgotten about how it works. And then when I make a change, I'm very nervous I'll break something because there aren't any tests. But again, those packages are still used by enough people, it's worth putting the time into it.

Yeah, so it doesn't factor into my decisions at all, but probably should factor into yours. But I am the wrong person to ask because I got to love that it's slightly.

That's fair enough. Well, you might not be the best person for this either, but we got into a whole conversation along these lines last night, and Asma asks, what can we do to help ensure the longevity of a package if something arises with the maintainer? What steps have you seen that led to success in that regard? What should we do to keep packages we like from being orphaned? And then that led into, like, is open source sustainable long-term and what makes it sustainable?

Yeah, so I mean, I think the orphan status is actually a kind of a good fallback. So basically a package will get orphaned if it is used by other packages and the maintainer doesn't respond to requests for feedback. And when a package is orphaned that means anyone can potentially take it over.

You know, ideally you want to do this with the blessing of the original maintainer, but if they don't respond—and in some cases, you know, that might be because they're dead—this gives us a community out to rescue packages. And, you know, I think we as a team have done that a couple of times. There have been packages that people, you know, just moved away from the R community and we've taken over the maintenance of them because they're important and it's good to keep that alive.

That's also part of the idea of this r-lib organization that we have on GitHub. It's particularly important for the tidyverse packages because they're used by so many people that ideally, before we take a dependency on an important external package, if it's really important, I would generally reach out to the maintainer and say, I kind of want right of first refusal. If you get sick of maintaining this package, please reach out to us first so that we can take it over if needed.

And then there's a few packages in r-lib maintained by other people, and basically any package in r-lib is sort of a guarantee that someone on my team will take it over if the original maintainer ever gets sick of it. So that's sort of how we think about it. I think we have a slightly longer view because we're paid to do this, which is much more sustainable, and so we want to make sure that all of the things that we depend on are going to be around in 10 years' time so our code can keep on working.

But, you know, often before it gets to that point, in many cases people just need a hand. There's a lot of people who are not expert R package maintainers and they have problems on CRAN and they've got no idea what to do, and they've got a bunch of other stuff going on in their lives, so it never gets to the top of their priority list. And often just an email saying, “Hey, is there anything we can do to help?” or doing a pull request which fixes the problems seems to be very much appreciated and kind of keeps things ticking along without any problems.

I think one thing we probably should try and address with CRAN/R Core is currently the way that you declare someone as a maintainer of the package is to give them the creator role in the `DESCRIPTION` file. And so that's a little awkward when someone else takes over maintainership from the original maintainer. How do you recognize that?

So I think one thing we did in magrittr, where this is a case of a package that was maintained by someone who's now, you know, kind of moved away from the R community by and large, and Lionel's become the maintainer. So we just tried to recognize that with a comment so we can make it very clear that Stefan was the original author and creator, even though someone else is the maintainer now.

Makes sense. So that kind of leads into—I don't know if you can answer a question like this, but why is the CRAN team so small?

Like, it's so important. Is that by design, or is it just that nobody wants to do the job, it's thankless, or basically what can we do to make their work easier? Because we need CRAN.

Yeah, I think unfortunately there's not much anyone can do about it. It's a small team who've been doing this for a long time and have very strong opinions about how things should work, and by and large they keep CRAN itself. So there's very little you can do.

I think the most important thing you can do is never respond to an email from CRAN, like never get into an argument with them, because it just sucks up everyone's time. You're better off just treating it like, if you're familiar with the paper review process, you have to treat it like a paper review. There's no point arguing with them; you just have to accept their comments and make the changes and then move on with your life. And getting into a long email thread with them just sucks up their time, makes them unhappy, and will make you unhappy as well.

Makes sense. So, the R community is already relatively good compared to a lot of other programming languages when it comes to diversity, equity, and inclusion. But do you have any perspectives on how we can bring more DEI to R development?

Yeah, so I think the kind of two areas of concern to me are, when you look at the R community, I think the thing that the R community is doing really well right now is particularly gender diversity amongst R users. I think the weakness is when you start looking at R package developers. I think that's starting to change a little bit, but it's still kind of early days. It's still overwhelmingly white dudes.

I think particularly racial diversity now is something that's more top of mind to me because I think R-Ladies has just been so tremendously, incredibly successful. I think that as that group of people mature, they will just naturally start writing more packages. It's certainly not something that we just ignore, but I think that just feels like that is all moving in a very positive direction, where it's not so clear, kind of, the racial diversity of R users and R contributors.

I don't really know what the answers are there, and I'm just trying to figure that out myself: what more I can do, what my team can do, what RStudio can do generally.

Okay. So this question's a little bit out of place in this group, but maybe a little lighter note. Maya asked, how do you decide the scope of a package and when to split a package into multiple packages?

I don't know. It feels to me like this is something I cannot articulate very well, but it's something like there needs to be some core idea at the heart of everything that's related together, and understanding what that core idea is changes over time. Like peeling back layers of the onion, it takes a while to figure out what the core idea is.

So I think you just know it, just some kind of sense, some weird sense to me, like, do these things kind of hang together? Can you explain relatively concisely what is the commonality across all of these functions? And sometimes you put functions in a package because it seems like the best place and it doesn't quite fit, and sometimes later on you realize, oh, they don't fit because they actually should be in this package, or actually you need to change this to make them fit together.

But I think that kind of striving for that kind of cohesiveness and this shared vision, I think it makes a package easier to understand because it's not just a conglomeration of random things. It's things that are related in some way.

I mean, I think one of the most rewarding but hardest parts of my job is kind of figuring out names for things that we don't have names for. Once you've got a name for a concept, it's much, much easier to talk about it and think about it. But until you get to that point, it's very, very difficult.

Part of creating a package is kind of making that nebulous idea concrete, and you just have to kind of accept you'll get it wrong and occasionally get to the breaking point where it feels like it's going to be less work in the long run to break the package apart and clarify the various pieces than leave them as they are.

That makes sense. On a related note, Maya also was asking, how do you triage issues, including especially making the call that something's out of scope for a package? Basically, do you have any advice on how to say no?

I think the challenge of saying no is primarily psychological. You need to figure out how do you increase your level of comfort telling people no, and the degree of difficulty on that is very much like, are you a people pleaser or not? That's just a bunch of personality characteristics. For better or worse, by and large I don't care that much about what people think, so it's relatively easy for me.

But I think the thing that has been helpful is accepting anything, it's always more work. This is where the maintenance burden of a package comes in. When you start adding things, particularly if those things are not related to the core purpose of that package, it gets harder to maintain them and harder to keep them working. Some things, over time, you get a sense of, you're just opening the door to a huge amount of future work, and it's better to say no now rather than to let that drag out over multiple years.

I think in general, some of the other techniques I use are, it's better to say no now than in six months' time or a year's time. A quick no is not as good as a yes, but it is a lot better than a no that takes multiple years to arrive.

I think you also need to think of issues as not precious. They're not like your babies. If something really is a problem and you close an issue too soon, someone else will file an issue about that same thing. And sometimes it's that repeated message that many people are experiencing the same problem that has to trigger you that this is something that you should actually think about.

And I think finally, spending some time to write an empathetic and polite no is really useful. Once you've got that no, then you can recycle it in multiple places. I've got two: one that's acknowledging, yes, this is a bug, I'm really sorry it breaks your code, but we're going to make the call not to fix it because the cost of it is too high relative to the benefit. That sucks, but this issue is still indexed in Google, and if other people find it, they can upvote it and maybe it'll get to the point where we believe it's worthwhile.

And then the other one is just, sorry, it's a great idea, totally nothing wrong with the idea, but one of the things we really believe in is that good software development is about focus and keeping things really concise and contained, and so we unfortunately have to say no to your idea.

Most ideas, most things, we do say no to. So there's a sort of unfortunate asymmetry in that most of what I have to tell people about their issues is no, no, we don't want this new feature. That's, I think, part of being a software developer, software maintainer.

Kind of related to that, we had, just in the chat, Jake asked, what do you think about, or do you have an opinion on, the new discussions on GitHub?

Yeah, we have not looked into them yet.

I think the two reasons for my hesitation are, firstly, we want an organization-wide discussion, not one that's necessarily— a lot of packages are small enough that having an individual discussion forum is just like, no one will ever read them. It's just too small. It would be much better to have a kind of a tidyverse-wide discussion forum.

And then the second concern is, it's just another venue. It's like another place for us to monitor and help people learn how to use it effectively, and for us to learn how to use it effectively. So I think we'll just kind of see how that plays out a little longer.

It's nice in that it has some mix of Stack Overflow-y plus discussion-y type things, so questions can be answered and have an official answer, and then things that are pure discussions you can just discuss along the way. But yeah, I think we're just adopting a wait-and-see approach right now.

That makes sense. All right, so this year you released testthat version 3, which introduced the concept of an edition. How did you decide to do that rather than releasing it as a new package like ggplot2 or Jenny Bryan's googlesheets4?

Basically because so much of it is the same. The third edition of testthat is, I don't know, 95% the same as the previous version, and it's not a fundamental rethinking. It's not like all of the function names have changed or there's some different organizing principle. It's more like a shrinking of the API to say there's a bunch of stuff that we now kind of regret and we think you shouldn't use.

We can't just deprecate that for everyone because there's 5,000-odd packages using testthat today, and we don't want to break thousands of people's code. So the edition just seemed like a nice compromise: you can opt into the new behavior if you want to, otherwise you stay with the old behavior, and that is overall less maintenance burden than having two separate packages because there's so much in common between the two. And then there's just a few places in testthat that just have an `if` statement, like if it's third edition, do this; if it's second edition, do something else.

Fair enough. So Maya asked, do you have any tips for how to get people to collaborate with you on an open source project? And this might be another one of these where you can't answer because you're in a fairly unique position.

I think the one—let's see if I can remember the name of it—there's a really good book about this, *Working in Public*. Let me just put the link in the chat. *Working in Public* by Nadia Eghbal, which I'd highly recommend reading because not every open source project is kind of fundamentally about collaboration with multiple people, and indeed I think the majority of open source projects are not. And so if you spend all your time trying to get people to kind of collaborate with you, it's going to be ultimately frustrating because it's very, very difficult to find those people.

I mean, again, now, the way I find collaborators is to hire them. But yeah, even hiring people is really, really difficult. I think you have to think about it as building a relationship. And you have to accept that there's not that many people out there with the right combination of skills and the kind of personality that will fit well with yours.

So I think the main thing is just to appreciate that that's really, really difficult, and don't be taken aback if it takes a long time or you find it very difficult.

Okay. On the other side of that coin, John Leslie asked, how does the tidyverse team structure work for package development? How do you divvy up what to do on a package as a team? Basically, how do you run a team on package development?

Basically, it's built around the principle that it's very difficult to collaborate with other people. So in most cases, most packages kind of have someone who is primarily responsible for it. I think at the same time, we try and avoid—it's not your package. The package is kind of collectively owned, so that if someone criticizes the package, you don't need to feel personally attacked, and anyone in the tidyverse is potentially free to contribute to it.

But by and large, Thomas looks after ggplot2, Romain looks after dplyr, Gábor looks after a lot of the package development infrastructure. Most packages have an owner, and while other members of the team will kind of stop in and do PRs from time to time, by and large, one package is owned by one person who drives probably 90% of the development, just because having multiple people working on this thing at the same time just introduces all of these coordination costs.

So I think that by and large is a strength because we can work independently, we have these kind of loose guidelines that keep everything consistent. But on the downside, we're not very good at tackling projects that are big enough that multiple people need to be working on them simultaneously. That is not something I think we're particularly good at as a team, and something hopefully we'll try and get better at in the future.

Okay. I think we have a few more minutes, so we've got some questions from the chat. Actually, we've got two different questions about this: how do you feel about the base R pipe, and how do you think it will impact magrittr?

I think the fact that there is a base R pipe now is kind of like a tremendous compliment, that R Core has recognized that this thing actually really is useful and they want to adopt it. And this is not something that happened in isolation. There were a lot of discussions behind the scenes with me and Jim and Lionel in particular and R Core to kind of work out the details. So I think overall it's a great thing, and I think in the long run it's going to eliminate the need for magrittr in 90% of cases.

How are we going to kind of roll that transition out? I don't have a good sense of yet, because I think we want to move towards the base pipe just because it's better to have one thing that everyone uses than a whole variety of slightly different things. Part of the reason for magrittr 2 is that the magrittr pipe now works much more similarly to the base pipe. It's not exactly the same, but the places where the cases are different are now much smaller.

And then we need to figure out how are we going to slowly convert our packages to use the pipe. The challenge is that we have this promise in the tidyverse that all tidyverse packages work on the current and last five versions of R, so that means we can't depend on the pipe right away because if you use the pipe in older versions of R, it's obviously not going to work. So we have to figure out some way of breaking that deadlock so we can switch our packages to use the pipe sooner than in five years' time.

Right. So, and again, this might be one where you're kind of out of the mindset to be able to answer it, but do you have any advice on when to submit a package to CRAN rather than just keeping it on GitHub?

I think if you care about a package, you should submit it to CRAN. It can be painful, I don't want to conceal that, but the vast majority of packages, most of the time, it is very painless, particularly if you follow the advice in *R Packages*. I think there's some stuff that we haven't written up yet, and it's a little tricky because it's in flux, the initial submission always, but us internally now, our success rate for getting a package on CRAN on the first attempt is probably 90%, 95%.

So it's absolutely possible that you can have a really negative experience when submitting to CRAN, but that is thankfully pretty unusual, so I don't think that should weigh against you. And you can avoid most of the negative times by never getting into an email back-and-forth with CRAN. If they ask you to do something and it doesn't make sense to you or you don't understand, ask on a mailing list, ask on RStudio Community, ask on Twitter, find some other way to get the answer rather than going back and forth with them.

And for pretty much every problem that you've experienced, someone else has experienced it already and worked out the right thing to do, and it's just a matter of finding that person and getting their help so your package can go through smoothly.

Okay. And I think that's going to have to do it. We're going to have to wait for the blog post for the thought process on relicensing all the tidyverse packages because I think that will take more than a minute to answer. So I want to thank you very much. This has been great, and just thank you for being here.

Cool. Thanks again for having me.

All right, thank you. Bye.

Bye.
