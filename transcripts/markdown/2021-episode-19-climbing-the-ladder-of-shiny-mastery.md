# Episode 19: Climbing the Ladder of Shiny Mastery

Hello friends, and welcome to episode 19 of the Shiny Developer Series. My name is Eric Nance, and I am so happy that you've joined me for this episode. This one's an exciting one because you've heard me say in previous episodes that if you're getting into Shiny and you're trying to level up your skill set, this is really one of the best times to be doing it.

You've heard some excellent guests in our previous episodes that have been authoring some great materials on leveling up your Shiny skills. And the guest today is on that same thread, so to speak. And it is none other than RStudio's chief scientist, Hadley Wickham, the author of the soon-to-be-published *Mastering Shiny*.

In this episode, you're going to hear us talk about the origins of Shiny from his perspective and get some of his advice for just starting out with Shiny. And for those that are already familiar with Shiny, we're going to talk about some great lessons with debugging, how to level up your skills, and best practices for seeking help and contributing to the Shiny community. Well, let's not wait any longer. It is a real thrill to share with you our interview with Hadley Wickham.

Well, hello friends, and welcome to another exciting episode of the Shiny Developer Series. And I am absolutely thrilled to welcome as my guest of this episode the chief scientist at RStudio, architect of the tidyverse, and many other accolades that you probably know about. I'd like to welcome Hadley Wickham to the Shiny Developer Series. So Hadley, thank you so much for joining me today.

Yeah, thanks for having me, Eric.

Absolutely. So certainly many in the community, I alluded to it earlier, know you best for your contributions to the tidyverse and many contributions before that. But not many might know about your involvement with the early days of designing Shiny. So first, maybe in your own words, why do you think Shiny is so important in the R ecosystem? And then maybe you could elaborate a bit on how you were involved with the early days of Shiny development.

Yeah, so I don't remember exactly where this fit in the sequence of Shiny development, but I remember Joe and I were in San Francisco together and we visited a bunch of big internet companies like Airbnb and Pinterest and places like that. And one thing that came up again and again in our discussions with data scientists was the struggle of turning what data scientists were working on into dashboards that other people in the company could use.

And a very common pattern at the time, I think it still exists today, is that the data scientists would do the thing and then they would turn it over to the web development team to make the dashboard. And then there's a lot of back and forth explaining what everything means and how it's supposed to work, and it takes a long time to get on the web development team's schedule. Six months later you finally get the dashboard, and then by the time it's up, it's basically out of date already.

And this was coming up as a very common struggle amongst lots of people. And I think that really kind of drove the need for Shiny: how could we give R developers the ability to create compelling web applications that they could then use to surface what they've been working on?

Great. Yeah, that's great to hear that backstory. And certainly, for me personally, it's been a huge revolution in my workflow and it's enabled so many opportunities. As you alluded to before, we would always have to hand off these different stages of the analysis to another team, and there might be gaps in timing, gaps in understanding. But now with the data scientist or statistician involved in that end-to-end process of developing these applications, it's been a huge win in collaboration across multiple industries.

And you even alluded to the book, which we'll get to, but my industry of life sciences is one of the biggest customers of Shiny. So certainly, we even had Joe Cheng give a keynote at our first R/Pharma conference, and he was genuinely surprised by all the workflows we were fitting Shiny in. So we are very much appreciative of that.

Yep. I know we've had at least two people thank Joe and say, “You've saved me several hundred thousand dollars. We were looking at hiring a company to do this, and then I just started playing around with Shiny, and then over a weekend I created the app, the basic app that we needed.” It's, yeah.

Yeah, it's truly amazing. Yeah, both the time and the money and frankly the collaboration enhancements are just immeasurable in my book. So speaking of books, I was of course extremely excited when I heard that you were authoring *Mastering Shiny*. So maybe you could tell us a bit about the backstory and what inspired you to author the book.

Yeah, so I guess Joe is one of the victims of my book-writing advice, which is, writing a book is, I think it's quite simple. All you need to do to write a book is write for an hour or two every morning. And that's the secret to how I have written so many books. That's all you need to do.

Interesting.

It turns out that advice, I've given it to a number of people and no one has managed to use it successfully, because I think writing for an hour or two every morning is actually the hard part. And there's something clearly that I've internalized that allows me to do that, which I don't know how to put into words.

So Joe had actually been working on *Mastering Shiny* for, I don't know, a year or two maybe, and I was just really having a really hard time of it. And I just thought, I'd love to help him out, love to learn more about Shiny and how it all works. And I had kind of an open slot in my book-writing schedule and thought it'd be kind of fun to tackle it.

Wow, that's certainly an interesting set of circumstances, but it's also maybe a unique time for you where you're writing about a concept or a package here or workflow that, certainly, like we alluded to, you've been involved in kind of the early genesis of it. But it sounds like you were learning more about it as you were writing the book. And that's pretty fascinating as well.

It's a great way to learn. Yeah. The other thing I really like about it is, compared to *R for Data Science*, when I'm writing about something in *R for Data Science* and it just feels annoying or hard to use, I feel like I have to stop writing and then go and fix that little thing.

With Shiny, it's someone else's responsibility. So I can just kind of write about it and say, you know, this is a little bit of a rough edge, not a big deal, just work around it by doing this. Which is, you know, I've also filed a bunch of issues and did a number of pull requests to Shiny. But it is nice to write about someone else's work. And just that distance is, I don't know, I found that really enjoyable in the writing process.

Yeah, I did notice some activity in the issue trackers for not only Shiny but also some of the extension packages like shinytest and others. So I knew you were definitely learning and seeing some issues along the way. So that's great to have that collaborative development on multiple fronts.

And you alluded to it early, obviously, your previous efforts in authoring, like of course *R for Data Science* and *Advanced R*. And as I've been reading *Mastering Shiny* in the early web form, I have seen themes, at least in my opinion, where you're taking learnings or concepts from how *R for Data Science* is really about the analytical workflow, the data science pipeline. And then *Advanced R* is certainly coming from an engineering, going inside R and how it works perspective. So how do you think something like Shiny blends those two different frameworks together, in your opinion?

Yeah, I mean, I kind of think about it a little bit differently to you. I sort of bucket it in my mind a little bit differently. I think of *Advanced R* as being about programming. How does R work as a programming language and how do you do stuff? And then you've got *R Packages*, which is more about software engineering.

Like, how do you write big bodies of code that work and are maintainable and can kind of grow over a longer period of time? And then you've kind of got the data science side. And Shiny kind of touches on all of them. Like, you're using Shiny primarily to do data analysis. You've got to learn about this new programming framework of reactivity.

And then because Shiny has been so incredibly successful, people are writing bigger and bigger apps. And so you also need to learn a little bit of software engineering so that as your app gets bigger, hopefully the pace of development stays constant. Hopefully, maybe if you're lucky, it actually increases as you get better at it, rather than decreasing over time.

Which I think is the big—if you're working on a coding project and it just gets slower and slower and slower to do anything over time, I think that's a sign that there's something wrong with your software engineering process. And that's kind of one of the things we see a lot with Shiny apps. People make these incredible apps. We've all been surprised by how far people have been able to go to make these really useful apps.

And then we look at the code and we're like, “Oh my God, what are you doing?” Which is not the fault of the—it's like a testament to, like, you don't know that much about software engineering and you've created this incredibly useful thing. But it's really difficult for us to look at it and say, “This is what you need to improve,” because it's like you need to go back to step one.

And so that's hopefully one of the goals of this book, is to give people those skills so that you can start off with a simple app and it gets more and more featureful and complicated over time, but it doesn't become this kind of unmaintainable nightmare where you don't understand where the one reactive ends up firing 50 other things. What's going wrong?

Yeah, I'm certainly laughing from past experience. So I was one of the early adopters of Shiny, and my first, I would say, major app, it was exactly the trap that you just alluded to. I built all these different things together, and this was even before modules became a thing, which I'm sure I'll hit on a little bit. And trying to network all that together was just a nightmare.

But more importantly, I could not instill what my philosophy was to other collaborators or, frankly, even the future me. So it's certainly a lot of these principles that don't come natural right away, but once you adhere to them, it's a better product and it's a better experience for sure. So we can all sympathize with those things.

Yeah, and I don't want anyone to feel bad about the quality of their code, because the only way you can write good code is to write a lot of bad code. And that's exactly what I have done.

Oh, yeah. I remember you said that in one of your previous presentations, exactly.

Yep. Hopefully we can just skip you a few steps so you get into good code without going down quite so many dead ends.

Yeah, absolutely. So yeah, let's maybe dive into a little bit of the structure of the book. And one theme I want to touch on first is you do a great job of talking about, you know, what are the best ways to get started with Shiny? Certainly there are resources about it, but it's great to kind of see a recipe-driven approach to how you create your first app.

But my question to you is, as somebody who's getting involved with Shiny maybe for the first time or has basic familiarity with it, what are some of the expectations you think users should have before they embark on this journey as compared to maybe getting into, say, the tidyverse analytical workflow or things like that, in your opinion?

I think probably the two biggest differences are, like, you're going to have to learn reactivity, which is a fundamentally different programming model. And it absolutely takes a while to get your head around. Like, things still surprise me and I have to do little experiments or just ask Joe why it works that way.

And then I think the other part of it, which is another area where there's just so much to learn, is user interface development. Like, how do you actually make an app that other people who are not experts can use effectively? And I don't get into that in the book at all because that's just this huge, huge topic, but really, really important. But thinking about that and learning a little bit about that I think really helps make your apps more effective.

Yeah, it's interesting to see the different mindsets that come into play here. And yeah, what's great about this time in learning Shiny is that there's lots of great resources now that are hitting different themes even in more detail if you need to dive into those worlds. So actually, with respect to user interfaces, David Granjon is authoring the *Outstanding Shiny UI*. So that's a great place to go if you need to get into the nuts and bolts of that alone.

But when I first started with Shiny, the only resource we really had was the Google mailing list where Joe and others were frequent, and that's how we were trying to learn. So it's a much different time now.

And another part of the book that I was really excited to see, as I've been adopting more of the tidyverse-related packages in a lot of my work, including my Shiny app work, is how we can leverage tidy evaluation in developing your backend Shiny code. And you touch on a couple of great concepts that I didn't really articulate well in my head before, is that within tidy evaluation you have these constructs of `enquo` and env variables and then these more of the data variables. So maybe you could elaborate a bit more to our audience what that means and how that fits into using tidy evaluation with Shiny.

Yeah, I mean, tidy evaluation I think has had a lot of ups and downs. And it's just true, I think two years ago maybe someone posted on RStudio Community saying, “Is tidy evaluation destroying the tidyverse?”

I think part of the challenge was, like, it was so obvious to us the theory behind tidy evaluation was kind of correct and gave us a lot of power, but it has taken us a very long time to kind of crisply explain, like, what do you need to know to actually learn it and to use it? And I think what it's come down to now, I think what kind of captures why it is so difficult at first, is this idea: we use the word “variable” to mean two different things. And until you kind of disentangle those in your head, it's really difficult to use tidy evaluation because you don't have quite the right hooks in your brain to hang things off of.

And it's basically the idea that in R we use “variable” to mean two different things. We use a data frame variable that's like, you know, in the `iris` data frame there's a variable called `Species`. And we also use it to talk about objects that exist in environments in R, like the `iris` data frame is a variable in the `datasets` package, for example.

And the thing that I think makes tidy evaluation kind of challenging is now you've got this abstraction. You've got the name of a data frame variable stored in an environment variable. And first of all, until you've separated the two types of variable, that doesn't even make sense, right? You've got a variable that's stored in another variable. Like, what does that even mean?

But it's that indirection that's really at the heart of tidy evaluation: being able to capture, like, this is the name of a variable, a data variable, I'm going to put it in an environment variable, and later on I'm going to use it in the context where it's going to be a data variable again.

And so I think, I mean, my hope is once you get that kind of idea in your head—and the great thing about tidy evaluation, like, from a user perspective, is that you can use data variables and environment variables interchangeably. And that's, you know, like when you're subsetting a data frame, you can just say `Species` equals, you don't have to say `iris$Species`. But it's that ambiguity that then makes it hard to program with.

And the basic idea is like once you've identified what's a data variable, what's an environment variable, you can now use these pronouns called `.data` and `.env` to kind of be explicit about where things are coming from. And then, you know, after that I think things just kind of relatively naturally fall out. At least for the case of using it in Shiny apps, which is, you know, a slightly simpler case than all of the general possible cases you might want to use it in.

Right, and it reminds me, back when I was taking one of your workshops at RStudio::conf, it was about a couple years ago when you were doing an advanced tidyverse kind of workshop. And when you were talking about tidy evaluation, at that time it didn't really click with me, this concept with the different types of variables. But now after reading this chapter, once you start there, like if you start there, then you're able to decompose it successfully. It becomes much easier to harness than maybe when I first tried it a couple years ago.

So I know you alluded to you've learned a lot along the way, you and others on the team. But I think it really shows in how you've authored the material here. And I think it's a great win for Shiny authors to leverage these concepts effectively, especially if you have like backend code that's like doing data processing, data manipulation, and you have functions that are already doing this kind of thing. You don't have to like mentally shift to a different paradigm if you want to use it again. So like I said, that was extremely exciting for me to see that.

Yeah, it's great to hear.

Yeah, and I mean, am I an expert at it? Certainly not yet, but I know enough to be dangerous, as they say. So it's been exciting to learn about that.

And the other concept you alluded to that I think is the most fundamental in Shiny, in my humble opinion of course, is reactivity. It's really what distinguishes it from a regular R kind of analytical workflow here. And so what's your opinion, you kind of alluded to it a little bit, on some of the more challenging aspects of reactivity that users need to grasp across the different maybe spectrums of experience that someone might have with Shiny?

Yeah, I think reactivity is kind of challenging because like when you start using it like very simply and very initially, it's, you know, it's like magic, but it just works. And you don't build up like a mental model of what's happening. Just your outputs update automatically as your inputs change. And if you've never really thought about it, it just feels like that's just obviously how the world should work.

But like as your app starts to get more complicated, you need to start to kind of make that reactivity maybe like a little bit conditional. You only want to update this thing if that thing is true. It's very easy to kind of get yourself into the state where you have no idea what's going wrong and it's just magic, and you're just like kind of randomly changing things in the hope that it'll fix your app.

And I think at that point, then you really have to sit down and like say, well, now I'm going to spend a little time like really trying to understand the theory. And that's when I think like starting to think about the reactive graph and the arrows connect, you know, that's what I picture in my head when I'm looking in a Shiny app: how do all of these things connect together? And like the clearer you can make that, both in terms of like your internal mental model and how easily you can see that by reading the code, I think the better you become as a Shiny developer.

Yeah, it's definitely a learning journey for sure. Lots of things I learned the hard way, especially as you start mixing the concepts like reactives and observers and trying to figure out, okay, where do things launch, at what point? And there's nice tooling available that you alluded to in the book as well on drawing that kind of reactive flow, even in your head, kind of on paper at first, but then verifying: are your assumptions actually correct with things like the reactlog package that Barret Schloerke has been offering?

So that's definitely getting easier to find those issues, but boy, that's the biggest debugging nightmare sometimes. It's not so much an error, but it's like it's not firing at the exact time I want it. So that can be a frustrating experience. But I think with experience in reactivity, it hopefully gets a bit smoother.

I think the other mistake that's like one of the most common mistakes I see people doing is putting too much like non-reactive code in the server function. Like if you've got to do like a lot of complicated, you know, like data cleaning or data analysis that doesn't actually depend on reactivity, you're better off like pulling that out into a separate function so that your server app almost becomes like just the connections in the reactive graph. And then, you know, the more you can kind of condense that down and make it like a very crisp declaration of the reactive graph, the easier it is to understand what's going on.

Yes. Yeah, I wish I could mark like 100 stars next to that one comment because too many times I see people put these absolutely massive server files just inside reactives. It's so hard to decompose like where the problem really resides. Or if you can factor out that backend logic in dedicated functions, then it's much easier to just debug at those points when you need it, but then to rule out if that's the problem or not.

And I think that's another thing that comes through experience and more, like you said, kind of the software engineering principles. But certainly when I started with Shiny, it wasn't natural yet. But now the value of decomposing and making things more articulate in your intention of where you want to use backend logic and make your server files, whether they're in modules or in the overall server construct, easier to understand and easier to reason with, it can only lead to better things.

Yeah, yeah, and those skills, you know, they transfer to basically any place you're writing code. Like the better you can get at kind of extracting out a clear, concise idea and like isolating that so you can think about it separately, the better a programmer you become.

Yeah, right, right. And on that thread of kind of like learning and maybe getting help along the way, I was again very excited to see that you have a great section in the book about how you can effectively get help with Shiny. And this is where the concept of reproducible examples comes into huge play here. Now for me personally, Shiny has always been one of the more challenging areas to develop a reprex for.

But maybe you could touch on, if you don't mind, maybe on top of what you're authoring in the book for reprexes, what additional advice do you have for Shiny developers to help create effective reprexes when they're facing issues of say reactivity or anything like that?

Yeah, I think just to emphasize that like to me, the reprex is the tool that I use. Like if there's a problem, you want to isolate, like figure out exactly where the problem is. And like the more you can kind of throw stuff away to get to the heart of a problem, the easier it is going to be to figure out what's gone wrong.

And like as the author of the app, you can do that more easily than anyone else because you kind of know what's going on. Whereas if you want someone to help you and then you give them like a thousand lines of code and like one of those lines has a problem, it's really difficult to figure out what's going on.

And you know, it's going to be frustrating when you make your first reprex, like it's kind of slow and annoying, but it's absolutely a skill. You get better at it over time and then it makes it easier for other people to help you, and then, you know, you discover like 90% of the time when you make a minimal reprex, you're like, oh, now I know what the problem is. Like it's obvious now. Like you don't need any sophisticated programming knowledge once you've got down to the heart of the problem to recognize what's gone wrong.

And you know, that's why like everything we do, whenever we have a problem we always start with a reprex and trying to narrow it down to the smallest amount of code. And I think as you get better at it, I think that's something I now kind of like—it's kind of fun.

Like, it's definitely better when people come up with a minimal reprex themselves, but it is something I enjoy: like, here's 100 lines of code, now I'm going to get it down to the three lines of code that actually illustrate the problem. And that's kind of like a fun little game.

Yeah, the learning journey that I'm on is, as I develop these apps with, say, 5–10, maybe 20 modules inside, and they're all kind of networking with each other, passing things back and forth, that when something goes wrong in one of them, how I can isolate it to maybe that one specific module, to find the best way to do a reprex that cuts off the fluff that it doesn't need if I want to post to, say, RStudio Community or somewhere else.

And admittedly, that's the part I'm probably the weakest in because when I deal with issues at Shiny at my day job, people usually go to me for the Shiny questions. So I don't have all the expertise, or I'm trying to develop it, but then if I want to get help, I got to figure out how to decompose a lot of that other unnecessary logic that isn't really impacting the problem. So I'm going to certainly be practicing that, but that's a journey I'm on currently.

I think that also helps you, like, as you do that more, you'll get a better sense for, like, when you start designing something, there's a little voice in the back of your head: am I going to be able to debug this later, and could I make the design a little simpler? I forget where this comes from, but there's a kind of a saying: it's always harder to debug code than to write code.

Interesting.

So if you write code that is like you at your smartest, you're not going to be smart enough to debug it. You can't write code at the peak of your abilities because you won't be able to debug it. You've always got to kind of claw it back a little bit so if something goes wrong there's a little intellectual headroom for you to deal with it.

Yeah, now I had a situation with a colleague yesterday. We were debugging a Shiny issue, and I think he was very smart in how we got to that piece, but then trying to decompose why something wasn't firing, yeah, we ran into all sorts of hurdles. And I think we walked into that one whether we liked it or not.

So a couple more things I wanted to touch on: from a developer perspective, what we're seeing now, especially in the industries that we see Shiny prevalent in, is that we're often working with multiple teammates on even a single Shiny app as they get bigger in complexity. We may have different parts of the logic that are more for, like, ingesting data versus doing some analytical workflow, maybe with HPC technology.

And this actually reminds me of the example that you outlined in the module book where I was networking all this different workflow together. And in that case I was the sole developer, but now sometimes I got multiple members helping me. But maybe you could let us know from your experience in developing the tidyverse with your team at RStudio, maybe what are some thoughts about enhancing the developer type of collaboration as you're engineering these more complex apps? And maybe you could talk to us about.

Yeah, I think there are two things that feel particularly important to me. The one is trying to decompose things as much as possible and then just having a few kind of connection points between them so that people can work largely independently on different parts at the same time. And they're only connected in these few ways, so it's relatively easy to iterate on one thing and not break everything else.

And that's, I mean, that is, I don't know, maybe the hardest kind of software engineering skill: figuring out how to decompose things into independent pieces. And you do it wrong for a long time and then slowly you get better at it. And I don't know, I wish there were some shortcuts, but I don't know them either.

I know for me, when I knew an app was probably going to be bigger than I initially anticipated, I would even use modules in the case where maybe that module is called once because that's still a separate piece of code that another developer could work on and I could work on something different. But then I could be the one that kind of brings it all together and we can, yeah, do that in parallel. That's certainly been a huge win for me.

I think the other part is really kind of investing in shared conventions so that while most of the time you stay in your lane, if you do need to touch someone else's code, it's very natural. Like, it feels like it's your code, it uses the same style, it uses the same conventions. You can kind of drop in and basically understand how it works.

And I think that's something that we have in the tidyverse team. The things we spend the most time kind of discussing are those big-picture design ideas so that while, by and large, everyone kind of maintains their own set of packages, anyone can kind of jump in and easily make a fix. They know what the policies around naming things are, they know how to document, they know what the basic style is. And it just makes it much, much easier to be collaborative.

Like, you don't want to force that kind of tight interlinking where people have to be constantly kind of communicating back and forth in order to get anything done. But when people do want to collaborate, it's just easy. It all feels like the code has all been written by one person, even if you might have forgotten how some of the code works.

And that probably was my weaker area in a recent project: we had the whole decomposing of these different distinct components, but then they took a completely different approach architecturally than what I would do in certain parts of the app. And it was difficult to kind of reconcile when I brought all that together, to understand what their reason is for that kind of logic and their conventions on variable derivations and everything. So that's something I'm going to try to do in the future too, is have kind of a unified developer guideline, developer syntax that we all can follow through, because it is more difficult to debug when it's written from a completely different perspective than what you're used to.

Yeah, and I find that the other thing I've been trying to do more of lately is when I make a small breaking change in a package, I will do pull requests to all of the packages that it affects. And that's been really interesting. I think that that's been really useful at building my empathy with developers because, as well as breaking it, I'm also doing fixing.

But it's also just really useful to see, like, what are the things that are working well, what are the things that we've done well about explaining how to develop packages, and what are the things that we could do better at? Because there's some packages that are just really hard for me to fix because I'm like, you know, I don't know where the light switch is, kind of. And that just makes it very difficult to quickly figure out what the problem is and fix it.

Yeah, that's excellent advice. Like I said, I'm going to take a lot of those learnings as I develop more Shiny apps in the future.

The other thread I wanted to hit on is more of the community aspect. So as we've seen the tidyverse gain popularity and gain traction in the R ecosystem, you have done an excellent job with your colleagues at RStudio on making the onboarding of getting involved with the tidyverse easier. I think of, after the previous RStudio conferences, having the tidyverse developer days where we all could get together and share ideas on fixing issues.

But the Shiny community I think is also gaining a lot of traction as well. So I'm just wondering, do you have advice to those maybe getting involved with Shiny on ways they might be able to connect with others in the Shiny community and learn from each other, from your perspective?

Yeah, that's interesting. So I think one thing that's different with Shiny is how quickly it feels to me like the ecosystem of packages around Shiny has grown. Like, there's dozens, more than dozens, 50–60 packages, more even, that kind of build on Shiny in some way.

Yeah, you should see the description file of one of my bigger apps. It probably has like 45 packages, and more than half of them are Shiny-related.

Yeah, so I think that somehow that makes it like the tidyverse. There's sort of a much stronger locus of control that's kind of centered around my team, whereas I think Shiny is much more diffuse. So yeah, I think that it's sort of interesting, and I don't know what RStudio could be doing to kind of bring that community together and to keep people talking to each other.

Discoverability pretty quickly becomes a problem. Like maybe there is a package out there that will really help you solve the problem you're working on, but how the heck do you find it? And on the flip side, as a package developer, what should you be doing to market your work since you put all this time and effort into it? How do you help people actually discover it so it can help them?

Yeah, it's a big issue, but I'm certainly doing my part with things like this developer series to highlight some of these. But certainly I'm only one person, so hopefully others will be along that journey.

But I know I benefited from the networking I've gotten at various conferences—maybe they're industry-specific—but also just putting things out there like example apps. And certainly what RStudio has done with the Shiny contest has been a huge benefit as well. So you get to see how people are blending these different packages together. Then you can kind of see unified themes on ones that are appearing maybe more common than others, and you can kind of grok then what are the ones that you think you should be investing in.

But it is—I won't say a Wild West, but there can be a bit of variation in what these packages are doing. So you definitely need to have a more honed-in perspective and make sure it's useful for the project you have. But from my experiences, the community's been very welcoming. They love when we report issues, they love when we can contribute pull requests to enhance a package, and I've certainly done that for a few of them. So I hope it just grows over time, but I think it's an exciting journey to be on for sure.

Yeah, and I found that there are a few packages that I talk about in the book, and basically whenever I start using a package, I discover a lot of little things that kind of bug me. And I file like 10 issues or something, and the developers are really happy to kind of dig in and fix them, which is awesome.

Sure. Yeah, and I know that now I'm in a particular industry where I have to keep a lot of things close to the vest, so to speak, but as we start to build examples that mimic real-world usage, that's when we get the opportunity to do more networking with other developers and share our ideas, and maybe for future enhancements. And certainly, yeah, I think we all can benefit from that.

So I guess to kind of wrap things up here, the book is still in progress, but what's your expectations for when it will be finished and in the hands of—in paper form?

So the goal was to finish it today, but I did not make that goal. So the goal is to finish it next Friday. So that basically means I'm kind of done with all the big-picture writing. Then it goes over to O'Reilly for all the—you know, they start assembling the book and making sure all the images are the right size and do a bunch of proofreading and stuff.

So I think it's probably under six months away now, hopefully. I think probably three to six months away, I'd imagine, before you can get a physical book in your hands. And then, you know, the content on the website is basically done.

Oh, today, really? Okay. Sure, sure.

Yeah, well, if you've been waiting to start reading it until it's finished, wait no longer.

Well, I'm one of those people—I'm an early reader, so to speak. So it's been great to see the evolution of the different sections in place. And yeah, it's been—I mean, as kind of an aside, the open publishing model that started with things like *R for DS* has been so helpful to the R community. So I'm so thankful that you followed that same principle here so we could kind of see the development in action and comment on ideas as you were reaching out to the community on authoring certain sections.

I know you would reach out on Twitter sometimes and say, “Hey, I'm authoring this section, any advice?” So that's really been benefiting everybody, I think.

Yeah, I mean, I love it too because if you just sit down to write a book and you get kind of no feedback, it's so hard to keep your motivation high. And even when people are reporting problems or complaining about things, it's still like a positive to me because at least they read it and they care enough about the complaint, and that keeps me motivated. So—

Yeah, yeah, getting that feedback is so helpful. So I guess one last kind of question to the Shiny audience is, do you have some last bit of advice, on top of course reading *Mastering Shiny*, of how users can kind of level up their skills as they start to transition from that basic familiarity to developing more complex applications?

I think that the best advice I can give is to make sure that you are setting aside time to kind of improve the quality of your app—not so that what it might do stays exactly the same, but the quality of your code increases. And making sure that you understand why that's important because it allows you to keep the pace of development up over time.

And then also selling it to your boss or whoever: “I'm going to be working on this, there's not going to be any visible outputs, but the ease at which I can maintain this is going to improve and my software engineering skills are going to improve.” And if you can regularly invest in your programming skills and your software engineering skills, that's something that compounds over time and you get better and better and better.

Yeah, well, that's an excellent way to wrap that piece of it up. So in closing, if anybody wants to get in touch with me either about the book or about anything else, what's the best way they can get a hold of you?

Twitter and GitHub.

Oh, that's certainly where I've been interacting with you a lot.

Yep.

That's great. Well, Hadley, again thank you so much for joining me for this episode. Again, on behalf of the overall Shiny community, we are so excited to see your efforts and, you know, helping us on the journey of learning Shiny with this excellent resource. And I'm sure we'll be hearing more about you in this space even in the future. So—

Yeah, thanks, Eric.

All right, great to talk with you, Hadley. We'll be back right after this.

Yep.

Well, that was extremely exciting to hear what Hadley has in store for us with this excellent resource and the advice that he gave us from his wealth of experience with obviously authoring the tidyverse-related packages and coming at this from the practitioner standpoint and the software development mindset. It's just such a great time to be learning about these concepts in Shiny because, as I alluded to in the talk, a lot of these resources simply were not around when I first started with Shiny. So you're coming at this at a great time if you're kind of new to this journey.

So if you want to hear more and be up to date with the great community of Shiny, certainly the best way to get in touch is to subscribe to this very YouTube channel, use the little links below. And all the resources that are mentioned in each of our episodes is posted on our official website of shinydevseries.com. And also keep an eye on RStudio Community. We'll have some posts there in the near future as these episodes are being published.

And I have lots of plans for future guests this year, and you'll be hearing about that across all the spectrums of Shiny development. And they'll be really exciting. And of course I'm going to be continuing my live streaming efforts so I kind of learn out loud with all of you and try some fun projects. And certainly I might do some more on that little fun racing initiative I've been a part of.

So okay, so once again, feel free to get in touch with me. I'm on Twitter at @thercast. And also, like I said, at shinydevseries.com, you'll have a contact page that you can forward your request to as well, and I'll be glad to talk with all of you.

All right, so that's going to wrap up this episode of the Shiny Developer Series, and we will see you next time. Bye-bye, everybody.
