# Grammars of Data: lessons from ~20 years of the tidyverse

Hi. So, my goal today is to try and share a little bit of what I've learned from working on the tidyverse for the last 20 years and then try and speculate a little bit about what are those things that might still hold true today, because of course the elephant in the room is AI, who's going to try and squeeze right past us.

And this really does feel tough because it feels like AI has kind of come along and just torn up many of the playbooks that we've had, whether it's for the career or reaching out to the community or programming or open source. It's really hard to tell what's still going to remain relevant over the next 20 years.

So, I'm going to start by talking a little bit about the tidyverse in case you haven't heard of it. How many of you here have used the tidyverse? Okay, well, we'll go pretty quickly then.

So, if you've forgotten, the goal of the tidyverse is to create a language that you can use to solve data science challenges with R code. So, it's fundamentally tied to the R language. And it's really connected to my model of data science, which starts with importing your data, then doing some tidying to get it into a form that's amenable for further work, and then you get into the loop of understanding, of visualizing, of transforming, of modeling your data. Then you're going to conclude with communicating that work to someone else.

And all of this work you're doing in a programming language. You're not pointing and clicking, you're typing, you're communicating to the computer with code what you want it to do. And one of the goals of the tidyverse was to help you not get to a peak of success where you have to struggle the whole way, but to help you kind of fall into the pit of success. So, hopefully, if you do not know, ope is what Minnesotans say when they have an accident.

And this is very much in line with the vision of John Chambers, who created S, the language that led to R: that really the goal is to allow users to start in an interactive environment and to kind of gradually just slide into programming without really kind of knowing it or learning too much about it, but eventually over time they become more and more sophisticated programmers. And it seems to have worked.

So, what I've kind of come up with is three things that I think have mattered to the tidyverse over the last 20 years and will hopefully continue to matter for a long time to come: abstractions, tools, and people. And so, for each of these my goal is to give you a few of the reasons why I think they have been important, to kind of speculate on why I think they'll continue to be important, and then to kind of give a few pointers to my work and some of the other folks at Posit along these lines leading into the future.

So, when I think today, if I was going to sit down and teach someone data science, what would I teach them? I still love programming, I still love to produce code. I pretty strongly believe that reading code is still really important, particularly if you're doing data science, but it's clear that the ability to write code is much less important than it's ever been. But what is still important? I think some of these abstractions are really useful to know.

So, when I kind of look back at my work, I think one of the really important things is thinking about tidy data. This idea that it's really useful to get your data into a form where every column is a variable and every row is an observation. It's probably easy now to not have tidy data because a coding agent will just grind away at the problem; it will solve it using whatever horrendous, awful code it has to use to work with whatever structure your data is currently in. But I also believe that if you upfront say, hey, make sure my data is tidy, you're going to end up with code that is easier to understand, it's going to be easier for the agent to write, and it's going to be easier for you to verify that it's correct.

So, I think the principles of tidy data are still really, really important, even if a lot of the knowledge of, like, how do I tidy this specific dataset, maybe is less important because an agent might be able to figure that out today.

The other thing that I think about is ggplot2 and the grammar of graphics. And certainly today, does it matter if you know the theme syntax for ggplot2 so you can control the size of the font or the number of ticks on an axis or the angle at which the text is? That's now, I think, safely information that you can just allow to fall out of your brain and an agent to take over.

But the fundamental idea of the grammar of graphics, I think that is still so incredibly powerful because it gives you a cognitive framework for understanding visualizations and it gives you a precise technical vocabulary to talk about them. And I think that's going to pay off regardless of whether you're talking to another human, formulating the thoughts in your head, or communicating them to an agent.

And so, to me, the core idea of the grammar of graphics is when you produce a visualization, that's fundamentally a mapping from things in your data, variables in your data, to aesthetic properties that you can perceive, like color and shape and size. That's mediated by a scale; that's what controls the details of going from a number to a color or an enum to a shape.

It's rendered by a geometric mark like a point or a line or a rectangle, optionally transformed by some statistics. Maybe you're doing a histogram, maybe you're doing a box plot, you're not displaying the raw data anymore, you're displaying some distributional summary. And finally, all of that's going to be laid out on a coordinate system, typically Cartesian, but also very commonly, if you're working with a map, you don't want to use a Cartesian coordinate system, or if you are working in polar coordinates, which is often also very useful.

So, I believe those abstractions are still powerful and important because they give you a way to break up these big, thorny problems into smaller, self-contained pieces. When you have those abstractions, you have a better ability to think about a problem and you have a better ability to communicate that to an agent.

So, abstractions are important, and I think one of the things that's exciting to me is that AI gives us the opportunity to bring those abstractions to new audiences. So, one thing that my team has been working on recently, Thomas Lin Pedersen, Teun van den Brand, and George Stagg have been working on, is ggsql. And if you know what ggplot2 is and you know what SQL is, you can basically guess what ggsql is. It's a SQL-inspired syntax for the grammar of graphics.

So, this is what ggsql looks like. It starts out with some regular SQL code. You're going to generate a dataset and then you're going to visualize it. Here we're mapping the bill length to the x position, the bill depth to the y position, the body mass to the fill color.

We're going to visualize that using a point. We're also going to add on top of that an annotation, a line that shows us a slope of 0.4 with a negative y-intercept of -1. We're going to map the body mass to the fill color using a bin scale and then we're going to add some labels.

And then we run that with ggsql, we get something that looks like a very classical ggplot2 graphic, but now we have something that's 100% accessible to someone that only works in SQL. And I'm pretty excited about this because I think the grammar of graphics is an incredibly powerful framework for thinking about visualization, and this is not something that SQL users have had access to in the past.

The other reason we've been working on ggsql is it's also sometimes nice to generate a visualization in a language that's kind of guaranteed to be safe. If you're generating R code to create ggplot2 or Python code to create matplotlib, that code can do anything, right? Hopefully, it's only going to create the plot, but it could be doing whatever to your computer. Nice thing about SQL, you can run this and you can know this isn't going to go and delete files, it's not going to read your passwords and email them to maybe Grok. It's really newsworthy.

Okay, so I think abstractions have mattered and continue to matter. The next thing that I think really matters are tools. And for me tools have always been this lever that has allowed me to have a much bigger impact than I could without them.

And when I think about the sort of tools that we have worked on, this is not just the tools for data science, but we very quickly got to a point where we were developing so many R packages that what we really needed were tools to help us develop R packages. And so, this is what led to the development of a lot of the key kind of software engineering infrastructure for R, like testthat for unit testing, roxygen2 for documenting your package, devtools, which makes it as easy as possible to work with kind of a development version of a package rather than having to install it all the time, and then most recently pkgdown, which turns your package documentation into a beautiful website.

I think pretty much all of these things you can take for granted with Python. Python has had these for much longer than R ever did, but these were some of the tools that we realized we needed, these software engineering tools in R. And they fundamentally accelerated the pace of development because with unit tests, we could be much more confident that the code was actually correct and when fixing bug A, we didn't accidentally produce bug B.

And I'll talk more about this later, but the goal of software, I guess at least traditionally, has been for people to use it, for humans to use it, and humans need not just to see the code, but they need to understand what it does. They need good documentation, they need aesthetically pleasing websites that they enjoy browsing.

But to me, tools aren't just code. Like, another set of tools we have are checklists. I think checklists are an incredibly powerful tool when you cannot fully automate something.

So, this is the checklist—I know this is very difficult for you to see. It doesn't really matter, but this is the checklist that we follow before we release a new version of an R package. So, this is something that we have tooled up. We have an R function that creates a GitHub issue that has all these checkboxes that force you to work through our standard release process, that encourages you to follow all of the best practices that we've discovered over the last 20 years.

One of the, like, maybe surprising things that's part of our release process for major releases, minor releases, is writing a blog post. You are not allowed to release your package until you have written a blog post. And this is because one of our very hard-won learnings was that very reliably when you write a blog post, that's when you discover a bug that you haven't discovered the whole other time of developing the package. So, we now always do the blog post before we actually do the test.

And of course, we have a fundamental new tool now, and that's Claude Code. And I have found Claude Code to be like tremendously kind of fun and empowering. And here, for a few packages that I've kind of been noodling on recently, we've got on the y-axis the number of open issues, the x-axis is time, and you can see the points at which I have like decided to attack one of these packages with me and with Claude Code.

So, I've always been a very efficient issue closer. I say that not necessarily an efficient bug fixer, but I am very good at closing issues quickly. I think Claude has made me even faster at closing issues, but it's also increased the quality. Like now I actually fix more of those bugs rather than declaring them as won't fix, but I think you can see from this, like now I can fairly reliably in two weeks to a month close 100 to 150 issues.

And this is me doing this kind of as part of my regular job, squeezing it in between meetings. This has really like fundamentally accelerated my R package development experience. And I don't know if you can see this, but the kind of magic line for me is 25 issues because once you get below 25 issues, they all fit on a single page on GitHub, and I think that's a thing of beauty.

I've also been using this new tool, Claude Code, to make other cool tools. So, I have this package called bananarama, which is what I use to generate all of the images in this presentation. It's a YAML specification that allows me to declare a common style for all of the images and then allows me to say, hey, this is what I want, go away and draw it.

And the thing that's particularly important is it allows you to kind of anchor the—this is just a Gemini Nano Banana feature—but you can anchor the prompts with images, increasing the consistency across the images in your presentation.

And this feels like really fun to me. Like I am just having a great old time ripping through issues in R packages, but at the same time it also kind of feels like, well, when you kind of look at the outside world, there's a lot of crazy shit going on out there, and is it really the best use of my time to be fixing bugs in these R packages? So, while I love doing that, I've also been trying to force myself to just engage more in the fear and anxiety that AI brings to pretty much all of us.

And so, I want to talk about a new tool that I've been working on. I guess this is the first tool I've ever developed in at least 20 years that is not explicitly about R. This is a cross-platform, cross-language tool. Like everyone these days, of course, I'm writing a standalone command-line interface in Rust, but the idea here is to come up with a new specification for data dictionaries.

People have tried to do this many times over the last years, but I think it's time to take another look at it because I think it is so important now to encourage people to write down what they know about data because if you haven't written it down, your agents aren't going to know about it. And, you know, plot twist, actually this is going to help your human colleagues as well, and isn't that nice?

So, the basic idea of data dict is like very simple. You're going to declare, for each of the tables in your dataset, for each of the columns, like what are they? Oh, that's a string, oh, this is the primary key, and we're going to have some free-text description where you can include whatever you know, whatever weirdness and oddities, and we're also going to include a few examples because examples are so useful for both humans and AI agents.

And then `data-dict.yaml` is coupled, as I said, with a command-line interface. That's going to allow you to validate your spec, to validate the data using some of the really cool tools in Rust for producing beautiful, informative error messages that allow you to see exactly what's gone wrong and why. And the other thing that's really cool with command-line CLIs these days is you can make them completely self-documenting so that if an agent wants to use this, it's going to call data dict, it's going to see, oh, actually there's a couple of skills bundled here, and then it can read those skills and learn how to use data dict.

So, I think one of my early fears when AI was really picking up was like, this is great for ggplot2, right? There's like 20 years of ggplot2 code on the internet, great for me. What's going to happen with the next generation of tools? How is AI going to know how to generate their code?

And I think what we're learning now, the way we deal with that is if you're producing a new tool today, that tool needs to be self-documenting. And in many ways that's great for agents, but that's great for humans too, right? Great to bundle everything you need to learn the tool that you're trying to use.

And the last thing that matters, maybe the most important thing that matters, are people. And this has always been like front of mind to me, because if you build it, they won't come. Like you can make the best tool in the world and if you don't tell anyone about it, they're not going to use it.

And I think this is something that folks in academia often feel kind of uncomfortable with, this idea of like tooting your own horn or self-promotion, but seriously, if you don't tell people about the awesome work you're doing, they're never going to learn about it. Like your impact on the world is a product of the quality of the work and the quantity of people that are using that work, and I think you almost have an obligation, if you think you're doing good work, to tell people about it. So, I've always believed that marketing is really important.

One of the cool things I love about the R community is our culture of hex stickers. First of all, they are infinitely better than Python stickers because they tile the plane beautifully. You can put a bunch of stickers on your laptop and they don't have to overlap each other, which is a crime against nature.

And it's just such an amazing way for people to kind of express their personality and their humanity. So many kind of great conversations, connections that have been kicked off because someone sees, oh, hey, I saw on your laptop that you use this package.

I use that package too, that's so cool. So, that kind of community connection I think is super duper important too. We've also spent a lot of time working on cheat sheets, making it as easy as possible for people to learn a new tool.

But very, very obviously, like, the way the community works has changed. So, this is a plot of normalized Stack Overflow activity: answers, comments, questions, and votes. And you can see that basically Stack Overflow, like, it's dead. Stack Overflow is dead and AI killed it.

And I think that, like, of all of these things that matter, I don't really know what's going to happen with people and I don't have any particularly great solutions, but I just want to acknowledge that this massive change has happened. Like, was Stack Overflow the best community? No. Was it the friendliest community? Absolutely not.

Although I will say, like, compared to me growing up in the R-help mailing list, Stack Overflow was infinitely more friendly than that mailing list, if you can imagine it. So, I don't know what's going to happen, but we're going to need to create new mechanisms for community.

I do get the sense that we are sort of starting to, I think, recover from COVID slowly, that there is an increasing kind of desperate need for personal connection, particularly as more and more of us are just interacting with AI all day. I think there's, like, a growing need to connect with other humans, to share, like, our fears and anxieties and hopes and excitements about the future. So, this is not doom and gloom, but this is like, we're going to need to create new mechanisms to bring people together.

So, to kind of sum up, you know, the three things that I think have always mattered and will continue to always matter: abstractions, like breaking down complicated problems into simple primitives that help us understand them, that help us write code to describe them, super, super important. The tools we use, really important. I guess the counter to that is, tools can be intoxicating too, and you have to always make sure you're stepping back and saying, like, am I having fun or am I doing, like, the right thing, the most important thing?

And then finally, people are the most important thing. We don't know, like, the way communities operate has had a fundamental, irrevocable tectonic shift. We are going to need to figure out how to deal with that over the next five to 10 years.

And then just for the very last slide, you know, I just want to make sure that I express, like, I feel both, like, fundamental existential dread about AI, like, what does it mean for me, for my identity as a data scientist, as a software engineer, as a community builder, and this, like, excitement of this empowerment. You know, like, I vibe coded this talk timer iPhone app, which I never could have done before.

And I don't think that there's any resolving, there's no unifying these feelings. All you can do is kind of accept that you're going to feel these tensions pulling you in both directions. There's nothing you can do about that except accept it and, you know, try and take a deep breath and find other people to share those experiences with. Thank you.

And while we take questions, one of my unpaid interns is going to distribute 3D-printed snakes if anyone would like a 3D-printed snake.

Thank you, Hadley. We have a few questions on Slack. The first one is from Henry Schreiner. Can you convert this data dictionary to JSON Schema? It seems similar enough that it could be a mechanical translation format.

Yes, so one of the reasons for choosing, I think, YAML, particularly YAML 1.2 if you really want to get technical, is the sweet spot for a file format that is machine-readable, is human-readable, and agent-readable. Absolutely, you know, there's a one-to-one correspondence with some JSON document. Making people write JSON by hand is cruel and unusual punishment.

Question from Thomas Caswell. Will mailing lists make a comeback? Discourse instances, real-time chat only?

Yeah, I don't know. I mean, I guess this is an appropriate time for me to plug: I have a Substack. Actually, I don't know how to link to my—I don't even know how to show you. It's called—what is it even called?

I created this in an early age, but, like, I don't know. Like, this is one of my experiments that, like, yeah, it actually feels weird to say this, but I actually like people sending me emails now. Like, it's kind of nice to get a long-form email that I can read. So, I'm experimenting with this.

I'm trying to explain AI as much as I know about it as we go, but yeah, like, I think maybe mailing lists will make a comeback, maybe Discords. I'm kind of hopeful that maybe it's time to bring the in-person meetup back because I know that that in-person connection, again, is just so, so valuable and so satisfying.

Well, this is a big in-person meetup, and plus one on that. A question from Christian. Are you worried about how we will learn and discover new things that matter when cognitive outsourcing to AI is so available? A lot of the most productive AI users are leveraging their pre-existing skills when using AI.

Yeah, absolutely. I think it's, like, to me it's very clear, like, from plots—I can even find this plot again—from, like, the fact of, like, how, like, this plot, like, I am a massive winner from AI because I have 20 years of experience. I can very, very quickly look at a PR and gut-check whether this is correct or not.

Like, what does this mean for the next generation? How the heck are they going to learn when there's just this tempting siren of, like, I can just have AI do that for me? Yeah, it's scary. I am hopeful on the whole that I think this is a problem we can solve.

Like, we're going to need to discover new ways of doing this, doing things. It feels like maybe everyone should have one AI-free day a week where you're going to deliberately turn off your AI and do things, like, the old-fashioned way to practice those old skills.

But I'm also conscious of, like, I don't want to be the guy that's like, you know, back in my day I had to walk to school in bare feet in the snow uphill both ways, and now you're going to have to do that too just because I suffered, I'm going to make you suffer. Like, I very strongly believe that, like, I suffered so you did not have to suffer, and I always worry when I hear myself saying, like, the things that my curmudgeonly old professors said to me back in the day, that, like, we also don't need to make people, like, retrace our footsteps of learning. We can discover new ways for people to learn.

Maybe this audience will get one of my somewhat abstractly related quotes to this, but, like, ontogeny does not recapitulate phylogeny. Like, when you look at an embryo developing, it kind of looks like it's going through all these stages, like it looks a little bit like a lizard and then looks like a bird, but that's not really what's happening and we don't have to make people go through all of the same painful stages we did. We can figure out how to skip that and still have people learn.

Thank you, and one more question. I don't want you to miss your break. A question from Ken Williams. Great talk. What is the difference between documented and self-documented?

There is no difference, I guess. Yeah, I guess I don't really understand that question. As long as you've written it down, you've documented it. If you share that with other people, that's the whole point of documentation.
