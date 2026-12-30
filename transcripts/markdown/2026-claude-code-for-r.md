# Claude Code for R

Hadley, over to you.

Thanks, Ella. Let's go. Okay, you can hopefully see my screen. And you can still see my screen?

Yes.

Awesome. Okay, so thanks for having me. And today I want to talk about using Claude Code for R. And I'm mostly going to be focusing on programming, not data analysis. Maybe you can ask me a bit about Claude Code for data analysis at the end if you want, but I want to focus on using it for software engineering because that's what I've been doing a bunch of lately.

So, to give you a little bit of a sense of what I've been using Claude Code for, I have been doing like a little bit of vibe coding. So, I made my first Swift app so I could do a talk timer on my iPhone, which I guess I should be using today. I also made a live polling app in Go, and I also tried making an R package for generating slide images, which you'll see a little bit later.

But I don't really want to talk about vibe coding today because I think you hear a ton about that already. What I want to talk about is just using it for coding because Claude Code has very quickly become an essential part of my software engineering toolkit.

So, most recently I've been using it on dbplyr and testthat. And both of these are like big, important packages where they have to be right. So, dbplyr translates dplyr to SQL. It's eight years old. It's heavily used in enterprise workflows. testthat is used for unit testing in R. It's 16 years old and it's used by, I think, now over 10,000 R packages.

So, these are long-standing, established R packages used by tons of people where it's important to get it right. And so Claude Code has now become, I think, an indispensable part of my software engineering toolkit.

So, I'm going to start with a little bit of sort of provocation, and then I'm going to perhaps ill-advisedly have a go at doing some live Claude Code demos for you. And so, somewhat provocatively, I'm going to start with a quote, a quote from me. And that is: it's really starting to feel to me like Claude Code is just as important as Git for high-quality software engineering.

And I think this is a pretty provocative and maybe provoking statement, but I have been really impressed with the last round of models, particularly Opus 4.5 and 4.6, and their ability to write R code kind of in the small. They're not great at assembling like large chunks of code. They're not great at organizing, thinking really big and figuring out what problems you want to solve, but they're certainly like often better than me at writing functions that are correct.

And I should also say, like, I'm going to be talking about Claude Code today. That's what I use. I think the other tools like Cursor and Codex and Gemini, they're all kind of much of a muchness, but my sense is certainly for R code, Claude Code has the lead right now.

And if this statement is a little scary to you, you know, I think that's totally reasonable, but to me it feels like software engineering has changed irrevocably. The genie is out of the bottle and there's no way for us to stuff this back in. I certainly have like deeply ambivalent feelings about many of the consequences of generative AI and LLMs, but there's no going back. We have to like embrace this. We have to try and grapple with what this means.

But I think the good news is like this has not taken any of the joy of programming away from me. Like, I still love my job. I still love engaging with code. It's just the way that I engage with code has changed a little bit. Like, no longer is it me directly typing the code into the computer. It's me kind of like mediating my thoughts via Claude Code, who's then going to write a lot of the code.

And to me this is still very much like a one-on-one model. Like, certainly people are kind of spawning factories of robots who are doing their bidding, or you may have heard of Gas Town, which is even more disturbing and independent, and swarms of agents starting other agents and telling agents what to do. But I think there's definitely a fork in the path because while you certainly can use Claude Code to really increase the quantity of code you're using, you could also use it to increase the quality of code that you're producing.

And I think one of the things that's really interesting to me is that a lot of the best practices for humans actually turn out to be best practices for agents as well. And kind of weirdly and unfortunately, it feels like we're willing to do these things for agents that we've never been willing to do or have been less willing to do for our colleagues in the past.

But this is just things like having meaningful file names is just as important today. We'll hopefully see a little bit later, like Claude Code, when it's looking for files, it's going to take a stab at what you might name the file and glob through a bunch of directories. So, just as useful for your AI assistant as for your human colleagues.

Similarly, using consistent prefixes and suffixes for function names, for file names, in the same way that these help situate humans, they also help situate agents. Similarly, using comments to capture the why is really important. LLMs, I think, by default still tend to write a lot of unnecessary comments. Comments that just kind of explain what they're doing, which are not so useful, but you can certainly prompt them to do better and you yourself can continue to write comments.

And I think one of the things that I find a little interesting and surprising is like, I don't know, it feels like agents are better at reading the comments than I am. Like, they will actually read stuff that like previous me has written and take that into account, where it's very easy for me, like when I'm working on something, to skip over.

Another thing that turns out to be even more important for agents than for humans is like having high test coverage. You know, write unit tests and run them. And we'll talk more about this a little bit later, but I think one of the things that makes Claude Code like profoundly different to just using a chat on the web is this feedback loop, that it can write code and it can write tests and it can run the tests and see if they're returning the right thing.

And while there's certainly lots of potential failure modes there, that kind of idea of having the implementation of a code and expectations about the code written semi-independently, that really helps improve the quality of the code and makes it less likely that the agent's going to make a dumb mistake.

Another thing that I've found really useful is aggressively refactoring code bases. Refactorings that probably never would have reached the threshold of being worthwhile to do previously because the cost of writing code has dropped so dramatically with Claude Code that tackling these things is now much, much, much more worthwhile than it was before. And that helps obviously not just humans, but also helps the agents that are going to be working on the code. And similarly, like enforcing style guides, telling the agent what to do, telling your human colleagues what to do, super, super useful.

Because at the end of the day, I think it's still your code, like regardless of whether you have produced it by hand-typing it or you've used your kind of robotic amanuensis to take your thoughts and turn them into code, you are still responsible for it. Like, you have to own your work. Because if it goes wrong, you can't blame Claude Code. Like, it's your responsibility at the end of the day.

And I think it's just as important as it ever was to continue to sweat the details. Like, it's always been possible to half-ass writing code. It's easier than ever now. You can half-ass writing Claude Code code, but you can also like put the time in and the effort in and really sweat the details and get something fantastic out of it.

Because at the end of the day, I think like a coding agent can take you where you want to go, and it can often do it more quickly than you might have been able to do so yourself, but it can't pick the destination. You are still in the driver's seat, although not in this image. You are still like directing the process. It's like your responsibility to figure out like what is actually important, like what are you trying to do.

So, that's kind of the provocation. Like, I think Claude Code is really important, maybe a little provocatively, but I think it probably is as important as Git to me today. And we all have to kind of grapple, you know, there's a lot of big feelings around this and we have to be grappling with this because it can make you so much more productive, and not just producing more code, but producing better code.

So, now I want to show you a little bit about what that looks like. So, you know, I think there are really kind of four ways to interact with LLMs right now. The first is, and the place that I think pretty much everyone starts, is using a chatbot on the web. I think everyone's pretty familiar with this.

They can be great for writing R functions. They can be great for all sorts of questions. I'm sure many of you understand. Many people are using these every day for all sorts of things, not just R code.

And from there you can kind of go in two directions. The one direction, which I'm not going to spend any time on today, is you can start writing code to use the chatbots. Like you could use a package like ellmer, for example, if you're an R user, and you can use that for all sorts of data science tasks.

And in particular, I think one of the data science superpowers you get with ellmer and LLMs is the ability to turn unstructured data, whether that's text or images or audio or video, all of these types of data that, as data scientists, were pretty hard to wrestle with previously. You can use an LLM, you can use unstructured data to structured data tools to turn these into nice tidy rectangular data sets, and then you've got all of your existing tools to use with them.

The other direction I think you can go is, well, if you start writing code in Claude or ChatGPT, you're going to start to do a bunch of copying and pasting. And to me this kind of feels like the bad old days, like before Sweave, before R Markdown, before Quarto, where you'd be doing something in R, like you produce a nice plot and you copy and paste it and stick it into your Word document.

You know, and that's fine as far as it goes, but of course, you know, your data changes, you made a mistake in the code, now you've got to recopy and paste. And that repeated copying and pasting from one program to another is just a bad workflow. It's frustrating, it's prone, it's full of inaccuracies.

So the next place you might go is instead of using kind of an external chatbot, you might embed the chatbot inside of wherever you're writing code. And so you might have heard we've been recently working on this tool called Posit Assistant for RStudio, and we have Positron Assistant for Positron, soon to be unified so we'll have Posit Assistant everywhere.

But two big advantages here. Like first of all, you're no longer copying and pasting. The agents can now edit your scripts directly. And the other big advantage is they have so much more context about what you can do. They know what packages you have loaded, they know what variables are going on in your R session. Because they have all of that additional context, they can do a much, much better job.

And then kind of a step further away from that, the next step is moving towards these kind of coding agents where now you mostly just interact with kind of this text box in a terminal, by and large, and it's going to go away and do a bunch of autonomous stuff. It's a little bit hard to explain this. I'm going to kind of take my best stab, but we're going to switch to a demo shortly.

So if this doesn't make sense, don't worry too much. Hopefully you'll see more about how this feels in practice, because it doesn't feel like this is so different in terms of the components, but the feel of using it is quite different.

So what kind of makes a coding agent? Well, first of all, and kind of the least important difference, is you're typically in a terminal user interface rather than a GUI. I think this is mostly a cosmetic difference. I think we're seeing these kind of terminal user interfaces, I don't know, basically because I think every software engineer feels a little bit threatened by LLMs, and so we're kind of going back a little bit into this kind of nostalgic era of the '80s and '90s and interacting with the computer via terminal.

It's also just a big old custom system prompt with some advice about writing code. Again, not that useful, not that interesting. A bigger difference is it comes with a bunch of built-in tools. Tools for doing things like searching for files in the current directory or reading parts of a file or an entire file. And then also tools for changing those files, like creating new files or editing existing files.

And then the kind of the piece that brings this all together is that it can also run tools on the command line. It can basically run any tool on your computer, and that means it can run R code, and that gives Claude this feedback loop. It's no longer just blindly creating something, giving it to you, the human, to run and give it feedback. It's going to autonomously run code, look at the results, and then make decisions based on that.

And I kind of pulled this slide from a very old workshop I gave about developing code, developing packages in R using devtools, that this is what you're trying to do as a human, right? You want to build up a good feedback loop. No one reliably writes code correctly first time. I mean, maybe some people do; I certainly don't. But so you need some feedback loop. You need to write code and then test it to make sure it's correct.

And this role of unit testing is still incredibly, incredibly important. More important today than it's ever been because it gives you this kind of double-entry bookkeeping system where you've kind of declared what you want in two different places in two slightly different ways. And if those two agree, then the chances are that the code is correct. Of course, it's still possible to make the same mistake in multiple places, but much, much, much less likely to make the same mistake in two places in exactly the same way.

And so this is what Claude gives you, particularly when you couple it with some information about how to run R code. So when you're using Claude, you're going to have a `CLAUDE.md`. That is where you give instructions that Claude needs to know to use your tool, understand your tool.

And our kind of standard Claude setup has all of this information about, well, how do you run R code? Well, you use the `Rscript` command line, you call devtools and then you run that code. You run the tests, you do this. If you want to document the package, you do that. If you want to check the package, you do this. And so this gives Claude the ability to not just do stuff, but to kind of tell if it's done the right thing.

So let's dive in. Oops, and I can't swap my screen share. Let's dive in with an example. I'm going to try and hide my Zoom pane.

Okay. So I'm here in the roxygen package and I have found three issues that we're going to have a go at Claude solving. So we're going to kind of tier up in terms of difficulty, but this first one, let's take a look at the issue: “Parsing nimble code gives an unclosed curly bracket.”

And I looked at this issue earlier and it immediately popped into my head, I bet I know what's going on. And that is when you document something that's not a function with roxygen2, it automatically calls `class` on it so it can generate something. Let's see if I can give an example of what's happening.

So this is an example of documenting a data set. And whenever you document something that's not a function, it ends up in this kind of data set somewhat weirdly. And so if you document this specific type of object produced by the nimble package, you're going to get an error.

And I'm pretty sure it's because it's an object of class, and this reminds me of this very weird thing that if you quote a single backtick, it has this very weird class. So I kind of knew that from my background knowledge. I put that kind of hint in here. I bet we can simplify it.

Now I see that's not actually correct. It should be like this, now that I've actually tested that interactively. So I'm recording this knowledge in the issue. Like I think that's good practice. Like whenever I'm working on a more complicated issue, I try to record that knowledge in the issue. That's good for me coming back and hopefully the Claude Code will pick up on this.

So I'm going to open up a terminal and I'm going to launch Claude Code. So I'm just running this inside a terminal inside Positron, which is kind of crazy. And then I'm going to tell it what to do. And one super interesting technique is I can say, okay, just fix this issue. And it's going to think a little bit.

And so one of the things that says in the Claude Code is how to find out more information about the issue. So it's going to use the `gh` tool. It's going to download that issue and it's going to read all the comments. So it's doing much like you would do as a human, right? If I told you to fix this issue, well, the first thing you're going to do is go and read it.

And it's going to search. Okay, so it's gone off and—yeah, okay, okay. So it did that, it failed, maybe it listened to me. Okay, it's finally figured out, okay, I'm going to do this.

So one of the things that Claude Code does, like it's not particularly brilliant. What it is is it's dogged.

It is just going to grind away again and again and again, and it's going to make a ton of dumb mistakes. Sometimes it corrects itself, sometimes it doesn't, but this thing has grit. It's just going to grind away until it solves this problem.

So, it's doing a few little experiments, like, okay, I'm going to see what this is. Just doing some investigation. Okay, it's doing a little experiment where it's going to try and document it. It's not doing a very good job.

So, this is the type of thing where, if I wasn't in a talk, you could just let it grind away for—oh my gosh, what is it doing now? Okay, so it's going to make a whole entire package somewhere, and it's just checking with me that it's okay to run it. So, it's going to document it. It's fine. Sure.

It's going to read this file. I'm going to stare at it. Okay, it's just going to head off. I'm just going to let it do a bunch of stuff, and we'll see how it—

Okay, yes, awesome. So, it's finally created a reproducible example, right? Again, it's working much like you might tackle this as a human. The first thing it does is create a reproducible example.

And the kind of thing that's cool about the reproducible example is it actually went away and created an entire tiny little package, which is something, you know, maybe I would eventually do, but it's kind of annoying and would take a little while. This is interesting. Okay, so it's decided to fix it. It figured out what the problem is, and it decided to call the `escape_rd_braces` function. And then it's like, oh, actually, well, I need to create that function too. So, it goes away and does that.

So, now it's going to check it, and then we'll see if it's successful. Okay, so it produces it, and now it's going to add a test. So, that's good. And it's kind of figured out, actually, it doesn't have to recreate the entire thing, the entire document. There's this call to `format_helper` that it can actually use.

And it's added a NEWS bullet point, and it's going to go away and change it. And at this point I'm just going to open my Git pane and just see what it's actually done. That NEWS bullet. If we look at my `CLAUDE.md`, so this is all from—we have a helper in the development version of usethis called `use_claude_code` that will create this, but this just accumulates all of the little things it's done wrong when it adds NEWS bullets in the past. So, I've explicitly told it, like, okay, put the function name first and reference the issue number.

And what's changed here? Okay, it's added a test, and that looks correct. So, the one thing I might do here is it's a bit weird that you have to create a helper function. And I'm going to try and be realistic with the way I actually type.

The other thing that's great about when you're working with LLMs is I just slam my fingers on the keys and, you know, if various things are missing or out of order, then I'm just like, okay, go for it, and it will normally figure it out. So, if I was doing this for a human—oh gosh, no. Okay, so it's like, okay, I did this. Oh sure, actually wait, don't do that. There isn't. Okay, I'll take—oh, just keep going for it.

Okay, so now I've done this fix, and I don't yet trust Claude Code to do any of the Git stuff for me. So, now I'm just going to make this, call it “escape braces,” and now humans are going to read this, so I have to type carefully. And now I've already forgotten what issue that was. Fixes 1744. Commit that and push that.

So, what I'll typically do with a pull request like this, or in fact any pull request I do that isn't going to be reviewed by another separate human, is I just let this sit, ideally for at least 24 hours, so I've kind of forgotten what I did, because that's as long as my memory lasts. And then I'll come back and kind of look at it with fresh eyes, and then I can be like, okay, well, you know, this looks good or this doesn't. Problem solved.

So, let's now tackle a slightly—how are we going for time, Ella?

Got about 15 minutes.

Okay, I think we'll go. So, I'm going to skip this one, it's a little bit more complicated, and jump to this bigger issue, which is to move to a 4.0 dependency. So, let's switch back to Positron. I'm going to close this PR. I'm going to switch back to Claude.

And one thing I'm going to do here is I'm going to clear it, and this is basically—you don't have to do this, but I'm basically saying, like, I'm tackling a new problem now, so just ignore everything we've talked about, we're going to tackle something new. And what I want to tackle in this one is currently roxygen2 depends on R 3.6, but according to the tidyverse, our tidyverse backward compatibility rules, we can now move to R 4.0.

And so this is kind of a bigger job, so I'm going to say, “Come up with a plan for upgrading roxygen2 from R 3.6 to 4.0. Think about pipes, inline lambdas, and raw strings.” And this is what Michael suggested. So, the big thing, the big difference here is I'm asking it to come up with a plan. If it's a simple thing, I'll just say go and do it, but for bigger tasks I'll say, hey, can you come up with a plan first?

And so let's see what it's going to do. Okay, well, first it's going to research. Okay, it's going to actually do some googling to figure out what are new features in R 4.0. That's kind of cool.

So, you can see it's doing a couple of things at the same time. It's exploring the code and it's exploring what are R 4.0 features, and it's looking for that issue I pointed to. So, oh gosh, now it's reading the NEWS. Good luck with that. We'll see how it goes.

So, again, Claude Code, obviously it's not as intimately familiar with what we might do as maybe I am on a good day, but it's going to go off and do a bunch of research. It's just going to churn away, reading a lot of web pages, which also reminds me, this is one of the things that I keep meaning to do, which would be useful for humans too. Because in the tidyverse we're like five years behind the latest in R, I keep meaning to make us write a blog post. Like, we should write a blog post: hey, we can finally use R 4.0, what are all the cool new features in R 4.0?

Okay, so what's it doing? Okay, so it's come up with a plan. So, let's read the plan. It's going to bump the R version. Okay, that's a good start.

Oh, okay, it's forgotten about—strings as factors has gone away in R 4.0, so it can get rid of all of these. It can also convert single-line anonymous functions to use this new syntax, and it can use raw strings instead of these really complicated—let's see if we can find an example. I bet there's more in the tests. Look in the tests for all places.

So, this is really good because I can inspect its plan and I can be like, oh, okay, you've forgotten about this. Okay, so that reminded me. And I just have to think, I don't think it uses—another thing we might want to check is, does it use—so maybe it uses—oh yeah, so I can also say—

Oh yeah, so I don't know if I kind of skipped back there pretty quickly, but it created a regular expression to search for—yeah, look at this. It's looking for all of the places where there might be tons and tons of backslashes. One of the things—I think it might have gotten better now—but one of the things that I thought was really funny is that, at least when I tried this out a while ago, it would reliably create incorrect regular expressions. So, creating the right regular expression to find three backslashes in a row is just as hard for Claude Code as it is for humans.

So, it's going to churn away, and I'll also say, don't forget to look for that, indicate anonymous old style. And so it's doing stuff, I'm giving it feedback. It hopefully will integrate that nicely, but the big idea here is the complicated stuff, really, really worthwhile to do a plan, because then you can inspect it, look for any big problems, and then you can say, okay, Claude, go off and do that, which we won't have time for today, but we'll see how much longer it takes.

So, hopefully in a little bit it'll come up with an updated plan. It's searching, thinking.

Maybe a couple more moments on your talk for time for Q&A and wrap-up, please.

Yep, okay. So, we'll leave it there. It's come up with a good plan, and I'm going to quickly pivot to concluding.

So, what I wanted to really emphasize is that I think what you see so much of Claude Code in the media, with all of this sort of vibe coding and, you know, driving through the desert as fast as you possibly can, running over anything that might be in your way—absolutely you can do that with Claude Code, but there is, I think, an alternative pathway you can take, which is really thinking about quality.

And I would strongly encourage you to adopt that mindset when you look at Claude Code. And so, just to sum up—and I forgot to update these images, I guess. So, the genie is out of the bottle. I think software engineering has changed irrevocably.

Regardless of how you feel about that, you've kind of got to figure out ways to cope with that. But at least in my experience, you can still have a huge amount of fun programming and writing R code. And you just have to change your mindset that you're maybe no longer directly typing R code. You're talking with Claude Code. It is producing the code for you.

But you still absolutely get out what you put in. Like, you can create sloppy vibe-coded garbage. Sure, go ahead and do that if you want, but you can also use these tools to produce really high-quality pieces of art. It's not going to save you that much time compared to what you would have done previously, but I think you can go further, you can tackle problems in new domains, and you can still continue to produce really high-quality code. Thank you.

Oh, thank you so much, Hadley. That was so fascinating to hear your thoughts on that, but also to see in practice how it all works and how you use it. We've got about five to seven minutes for a Q&A. We've had 10 in the chat, and we've been asking people to upvote them because I don't think we've got time to go through all of them.

But the top question that you're getting is: if AI-generated code replaces our need to type code, what would you say are the key skills for a data scientist now? And I'm going to extend that slightly to data scientist and software engineer.

Yeah, I mean, the one thing that's obvious to me is, I think the relative value of writing code has decreased, but the relative value of reading code has increased because if you don't know what the code is doing, you're in a very, very dangerous place. So, all of those skills around reading and understanding and critiquing and thinking about code are super, super critical. I think that's one place where it's clear you still want to have a human in the loop. You still want to be checking what's going on.

The other thing, which is kind of harder to illustrate in a little snippet like this, is they just don't have a good sense of the big-picture stuff. Like, they don't know what you should be doing. I should say the other big difference between data analysis and software engineering is, in software engineering you have unit tests. Like, you know what the correct answer is, and you can enforce that.

When you're doing data analysis, when you're doing data science, you do not know what the correct answer is. And it's bringing this combination of skepticism and curiosity to it as a human, but that feedback loop is missing, and I think it makes it much, much harder. It's going to take longer for AI to really transform data science in the same way it has software engineering.

But certainly the cost of making a simple Shiny app to interactively explore some part of your data, that has dropped from being a multi-hour investment to maybe two minutes of work. And so it has really changed—I think it's really changing the trade-offs. So, I don't know how that's going to play out in the long run. Like, no one knows that.

But I think pushing for higher quality by doing more, by, instead of having to struggle to write that Shiny app, whip up a quick prototype, 100% fine to vibe code that. You're the only person who's going to be using it. You're going to use it for 15 minutes and throw it away. Like, as the cost of code decreases, the value of these throwaway apps increases, and it gives you that ability to really narrow in on an interesting bit of data and explore that.

Thank you. Yeah, it's so interesting what you say about the reading and the writing and how that balance shifts. I guess a follow-up question to that is our next most upvoted question, which is that there was a randomized trial by a pro-LLM organization that found that LLM-assisted bug fixers actually end up taking approximately 20% more developer time while the developer thought they were saving time.

And whilst, as I've said, he's not an active LLM user, your example kind of resonates for me, and this question popped up on the curly brace example. Would you have fixed this example braces bug faster on your own? What's been your experience?

That's an interesting one because I think that's a class of problems of, like, I know there's one line of code that I need to change to fix that, which is basically what the LLM did. But for me to remember where that line of code is, I mean, maybe I would have been able to track it down, but I don't think it would have been that much faster.

And the kind of advantage of, you know, if I was doing this in real life, I would have just let it prep while I was triaging other bugs. So, I would have been able to do something at the same time that I was tracking down that problem.

So, I 100% agree that it is very easy to fool yourself, to make yourself feel like you're moving faster with an LLM where you're not actually moving any faster than you were before. It just feels faster or more fun or different in some way, and you have to be alert for that.

But, yeah, you have to balance that. But certainly for me on the whole, I think it's a big performance boost for me, that it does make me a lot faster, maybe like twice as fast when I'm tackling a certain class of problems. And that is a pretty amazing performance improvement for me.

Well, when we think about how much you've got done without relying on Claude Code, your extraordinarily prolific output, this is an exciting time for our users and developers if you're going to be doubling your output.

So, that's actually counteracted by the fact that I have more meetings now, so I kind of feel like me plus Claude Code is productive. Me plus Claude Code plus meetings is equivalent to me without Claude Code and without meetings. So, I do enjoy that.

Okay, fair enough, fair enough. Well, Hadley, there are lots of other questions, and unfortunately we're not going to have time to go through them all. I'm not sure if you joined the Discord server, but if you're happy to do that and chat a little bit more, people would appreciate that.

But otherwise, thank you so much for coming along to be our keynote today and your support for the conference in general. We really, really appreciate you and all the work that you do for the R community.

I am going to switch over now to a brief closing for the conference. I know it's late, at least it is at our time.
