# I wrote this talk with an LLM

Okay, in an effort to keep things on time, I think we're going to go ahead and get started. If you are just walking in, there are lots of seats in the front, so feel free to come forward. And here is an official welcome to useR! 2025. Thank you so much for being here.

So you're going to see some R code. It's very creative. There is not a package that actually runs this code, and hopefully I haven't made errors.

First of all, one link to rule them all. If you have a question, it is hopefully answered on the website, and we're keeping the website updated throughout the conference. So if there are any last-minute changes that we are aware of, I will make sure that that gets pushed to the website.

You're always welcome to email the useR email address with questions or come find us at the registration desk, which is probably a much quicker answer for you, but that's a place to refer to. I sent an email out this morning with the day's highlights. I will continue to do that the next day and the following day as well.

Let's start with some thank-yous. First of all, thank you to Duke University for hosting us and for making the space available. Go Duke, indeed. And thank you to the Center for Computational Thinking for partnering to pull this off. A lot of the logistics as well as the program content and thinking through how to pull this off was supported by the center, so huge thanks to them as well.

And also thank you to all of our sponsors. You're going to be able to see many of our sponsors at the sponsor area in what we're calling Penn 3, I believe, right by the registration desk. So at any of the breaks, we encourage you to go spend time with them and chat with them as well. Not all of the sponsors are represented in person there, but we have links to their websites and their products and their ideas from the conference website as well. So we encourage you to visit that too.

Please review the code of conduct if you haven't yet done so, and note that as you scroll down on the code of conduct, you're going to be able to see the email address that's being monitored by conference committee members who are on site as well, who are the code of conduct liaisons, and they will be able to respond to you and chat with you if needed in real time too. If you have a question related to code of conduct, of course you're welcome to come and ask us at the registration desk, but I do encourage you to forward your questions there. It doesn't have to be a report. Questions are also totally fine.

A little bit about the stickers. Many of you have already grabbed them, but if you haven't had a chance to do so or it was quite busy at the registration area as you were coming in, we have stickers for personal pronouns that we encourage all to grab. The red dots on stickers mean don't post my photo on things like social media and whatnot. So if you are taking photos and sharing them on the internet, please be mindful of anyone with red stickers.

Green stickers refer to sponsors. There are a few people that have yellow stickers. Those are our photographers. Of course, all are welcome to take photos too. And the blue stickers indicate our keynote speakers.

If you're looking for help, find someone with a yellow badge or anyone at the registration desk. These bright yellow badges mean that these are conference volunteers. A lot of them are students from either Duke or surrounding universities who are also conference attendees. So at times they're participating in the conference and at times they're there, but they can always direct you to help or connect you to someone who can help. So please don't hesitate to reach out to them.

And we realize that many of you had not opened your bags or maybe not picked up a bag. We encourage you to do so. There's these wonderful socks in there. Thank you, R Consortium, for making those happen, and a little sticker as well as a tote bag that you can use forever.

A quick rule or guidance in terms of being welcoming and inclusive, for those of you who might be familiar or not: Let's try to exercise the Pac-Man rule, where if you're standing around, particularly at the poster session after this or at the event at the Nasher or by the sponsor area, and you make a full circle, it's really hard for someone to come through. But if you leave a slice of the pizza open, it's going to be a lot easier for someone to trickle in and for the next person to come join as well. So let's try to keep that in mind.

A quick overview of what's remaining today. In a few minutes, we're going to start with our first keynote with Hadley Wickham. Following the keynote, the poster session is out there and there's going to be food and drinks as well. There's soft drinks as well as alcoholic drinks, and for those we're giving away two tickets per participant. If you haven't grabbed one, find one of the helpers out there and they can help you with those.

There are 13 posters around. We encourage you to spend time with them. There is also, for a portion of the time, an R-Ladies networking event happening just in the classroom off to the side of the poster session. There should be plenty of time to do both, go in and out, so we encourage you to do both if you can.

Tomorrow we're going to start with a fantastic keynote and end with a fantastic keynote by Simon, and then we are also going to have about 40 20-minute talks and a sponsor session as well in the afternoon. One quick recommendation: As we were building the program, we thought about sessions as opposed to talks. So we encourage you to choose a session and stay in the session. Of course, you're welcome to go from one room to another between sessions, but there is no guarantee that the second talk started exactly on the dot 20 minutes in. So you may be losing bits and pieces of talks if you're doing that a lot.

And many of you have now gone from Penn Pavilion to Gross Hall. One of the sessions is going to be in this building on the second floor at all times. You'll see that that walk is even longer than just moving around Penn Pavilion sessions. So before you start your day tomorrow, you might want to look over the program and sketch out a plan for yourself.

We're going to wrap up tomorrow with an evening event at the Nasher Museum of Art. This is one of my favorite spots on campus. It is a gorgeous building and the galleries will be open as well, so you'll be able to peruse those as well as hang out with fellow conference attendees and get some food and drinks, again with the drink tickets as well. So we hope that you participate.

It is not a very long walk. It's about a 20-minute walk from Penn Pavilion, but on the conference website we have also linked to bus options and other options for getting there. If you would like assistance or help in terms of transportation, stop by the registration desk.

The next day we're again going to start with a fantastic keynote and end with one, and in between we're going to have a slightly shorter program: 24 20-minute talks and also 11 5-minute talks, the lightning round. So those are always fun to watch. We're going to try to keep our lightning talk speakers on track, so we encourage you to take advantage of those as well, and we'll wrap everything up by 4:30 p.m. I know there are quite a few folks who are heading out to the airport shortly after that.

And we hope that you share the love physically here while you're here, but we encourage you to share the love beyond Durham and Duke University as well. So if you're sharing things on social media, please use the hashtag #useR2025.

And we have done what R is good for and grabbed the code that those for the Melbourne, I think, useR! had written up for creating one of these hex walls and created one in the shape of a North Carolina map. For those of you who do spatial stats, that must be a really familiar thing. That big print is in Penn Pavilion right by the coffee area, so you may want to snap some selfies in front of it.

And finally, enjoy the conference.

All right, thank you, Mine. My name is Matthew Hirschey. I am one of the co-organizers with Mine here and I'm the director of Duke Center for Computational Thinking. It is my distinct pleasure to introduce our next speaker.

The Duke CCT, in addition to helping sponsor this conference, enables broad computational thinking for students, staff, and faculty all across Duke. We've been spending a lot of time thinking about computing, thinking a lot about LLMs and AI. If you've read the news lately, AI is kind of a thing. And so has our speaker.

Hadley Wickham is the chief scientist at Posit and he's going to be telling us about a talk that he wrote entitled “I Wrote This Talk with an LLM.” Now, LLMs, or large language models, are good at writing code. We'll see how good they are at writing talks, but they are apparently fantastic at roasting keynote speakers in the style of a limerick.

So one of Hadley's friends asked the new OpenAI model, the GPT-5 released yesterday, to roast him, and I am delighted to share that with you here today.

There once was a coder named Hadley  
Whose packages multiplied badly.  
You'd load one or two,  
But a dozen came through  
And your namespace got trashed rather gladly.

Please join me in welcoming Hadley.

Okay, good. Thanks, Matt. And I wanted to add to Mine's earlier thanks to also thank Mine, who I feel a little guilty because I kind of guilted her into bringing this conference on, I think. And I know it's a huge amount of work, so I owe you one, Mine.

Unfortunately, my talk abstract and title was a bit of a lie. I did not write this talk with an LLM, but I did make that abstract. So what I want to actually give you is kind of a no-bullshit guide to LLMs, and I think there's a lot of bullshit about LLMs in the air, so my goal is to hopefully clear a little bit of that, if my clicker works.

And I think probably many of you have kind of like big feelings about AI. I certainly do. There's a lot. You know, if you read about AI, like on the one hand there's so much unbridled optimism and on the other so much skepticism.

And as you start to engage with it yourself, I think you'll kind of experience both of those emotions because AI LLMs can seem both incredibly, surprisingly intelligent and also incredibly, surprisingly stupid as well. So I'll show you a few examples of that, but I think it's really like, if you don't feel conflicted about AI, that's weird.

My kind of feelings of existential dread kind of swing between mild and moderate. They're kind of currently on mild at the moment, but it certainly does feel like my identities as a software engineer and a data scientist are under threat, and it's very easy to feel kind of disempowered right now.

So one of the things I do that's not so helpful is I get drunk and donate money to good causes. I'm not going to promote that as a strategy, but the other thing that I've found really useful is just to try and do one small thing to make the world a better place.

So occasionally when I'm feeling particularly down, I'll just go out and pick up some trash around my neighborhood. And that kind of reminds me it's not my job to fix the world. All I can do is make my little bit of the world a little bit better.

And so I kind of want to give you a bit of that today. I want to give you some ways that you can engage with AI, with LLMs, that hopefully empower you and make you feel a little bit more in control of your future. And so my two goals today are to give you a handful of useful skills and to demystify a few of the many, many, many jargony terms that come with AI.

And I'm going to do this mostly in R using the elmer package. So elmer is a package that me and a few others at Posit have been working on recently. As you might kind of guess from the name, it's about using LLMs in R, and it has the honor of being the first package name which I've created by adding vowels rather than taking them away.

So here's some elmer code. We're going to start by loading elmer, obviously, and then I'm going to create this chat object. Here I'm using `chat_anthropic()`. I'll show you a few other models today, but this is my kind of starting place. This is my favorite model. And then I can interact with it, and I can interact with it from R in exactly the same way you can interact with it on the web.

And I think one of the things that make LLMs so hard to reason about or so hard to think about is they kind of turn upside down what we think of as computers being good at and what we think of computers being bad at. Because you think of computers being good at multiplying numbers together, but it turns out that LLMs are pretty bad at multiplying numbers together. They'll certainly do their darndest and get something that looks kind of right, but they'll be a little bit off.

In fact, they can't even count. So I asked this version of Anthropic how many letters are in the word “unconventional,” and I won't make you think too much: it's actually four Ns, but Claude confidently said two Ns. And then I asked it again and it said there are three Ns.

And then the cool thing about this being in R, well, I ran that 100 times, and 14 times it said there was one N, 76 times it said there were two Ns, and 10 times it said there were three Ns. So zero times it got it correct. This is a pretty easy problem.

Now you might notice I've kind of specified this model here, and that's because Claude fixed this problem. So now if you ask Claude how many Ns are there in “unconventional,” it gives you the right number. And this is not because the model has become more intelligent. This is because Anthropic is embarrassed by the fact that its LLM can't count the number of letters and has kind of adjusted their prompt to make it do this correctly.

And kind of interestingly, if you've been following any of the news about ChatGPT's latest model, it has exactly the same problem. Like, how many Bs in “blueberry”? This is a simpler problem, I think. I think there are two problems. Two, I think there are three Bs rather than two.

So LLMs kind of suck, right? The results are stochastic, the models are constantly changing, the difference between good results and bad results can be razor thin, this kind of term of the jagged edge, but they always give kind of results that look plausible. And it's pretty unusual for them to say, like, “Oh, I don't know,” or, “This is just my best guess.” They don't admit doubt or lack of knowledge.

So I think all of those things are true, and LLMs can do things that computers kind of could not. We can ask them to write poems. Like, give me a limerick about the tidyverse.

A coder who worked with great zeal  
Said tidyverse makes data feel real.  
With dplyr, wrangle,  
And ggplot2's angle,  
My pipe dreams are now a good deal.

Maybe not the best limerick in the world, but certainly a better limerick than I can come up with in five seconds. Or you can also use limericks to roast your colleagues. So I gave a talk at the JSM a couple of days ago and came up with a few roasts. I particularly like the one for Roger Peng: “Roger believes in reproducibility, which is great because his jokes and lectures reproducibly bomb every time.”

Or as Matt pointed out, you can of course combine the two, roast yourself with a limerick. And you can use LLMs to create art, and you can use them to make fun games. So I'm going to give you a live demo.

So I've asked it to create a fun quiz game that asks challenging questions about the tidyverse. So welcome to Tidy or Die. Okay, so let's see. You have a dataset called `sales` and you want to keep only rows where the `revenue` column is greater than 1,000. Which tidyverse function?

Okay, let's do a vote. So who thinks A? Okay, who thinks B? Okay, who thinks C? And who thinks D? Okay, let's say B. But that was way too easy.

Okay, so let's do a nightmare question. I have to say when it gets up to these really hard levels of difficulty, I'm like, this is totally wrong, but we'll see how it goes. Okay, I want to fit a linear model predicting values from row number, extract the R-squared value, and then return a tibble with group and I. Wow, okay. Which approach is most tidyverse elegant? Oh, yikes. I'm going to be like, hey, look, dude. I need a shocked silence, please.

So it's fun, right? And you can certainly use LLMs to stop learning about anything, but you can also use them to learn about things in new ways. Or there's lots of other things you can do a little bit more practically.

Here I'm going to take advantage of the first argument to `chat_anthropic()`, which is to provide a system prompt. System prompt is not something you can really use when you're using a chat app on the web. This is something that's going to set the tone for all of the following conversations, and I just say “be terse” here just so the answer will fit on one slide.

But just to demonstrate that, I think one of the things that is challenging about Google or search in general is if you know the name of the thing you're looking for, you can find out a ton of information. If you don't know what you're looking for, you can't. And kind of LLMs often give us that ability to say, “I'm kind of looking for this thing that I vaguely remember, like it does something like this,” and now you can get an answer. And I think that's tremendously empowering.

Or one thing that I did use recently as I was working on httr2 and I needed to add a new feature, I was like, someone must have thought about this problem before. So I asked it, and really the key thing it told me about was this leaky bucket algorithm.

And that algorithm and that metaphor was so powerful and so useful, but it would have been very, very difficult for me to discover that previously. Or as JD puts it succinctly, I think another thing that's challenging about LLMs is that they can be bad at simple things and good at complex things, and we can't just judge them. We can't just give up on them because they make these really silly mistakes on very simple problems. That's not really what they're designed for. They're designed to do things that computers are not traditionally good at.

So again, my goal with this talk is to give you some useful skills and to demystify some jargon. So let's dive in to talk about three topics that I think are useful. The first are using LLMs to extract structured data, to turn all sorts of data into nice rectangles. Talk a little bit about tool calling, which is a way to add extra capabilities to LLMs and to create interactive agents. And then we'll finally talk a little bit about how you can use LLMs to help you with your program.

So I want you to kind of key this up. I want you to take a couple of seconds, just look at this data here in a very simple vector, and I want you to think: how would you go about extracting the name and age of each person? While you do that, I'm going to take a sip of water.

So if you've ever collected data from humans, you've encountered situations like this. Mine was, I think, how many people from Posit here? There's like eight people from Posit here, and Mine was saying that everyone put a different name for our company, Posit, some different variation.

And if you look at this, maybe you could come up with some regular expressions. Like the age, you could use digits, but some people spelled it out. We've got the big 5-0. Names are even more hard. Names mostly are one word, but not always. They often start with a capital letter, but there's lots of other capital letters in there.

So trying to do this deterministically with code is going to be really, really hard. But this is something that LLMs are generally pretty good at, and you can do this just using text. You can say, hey, extract the name and age from each sentence I give you, and I can give it a few sentences. And I won't expect you to remember. You'll just have to trust me that this is working correctly.

And by and large, this is a sort of task that LLMs do pretty reliably. They're not going to hallucinate because all the data is there. It's just finding the right thing. But wouldn't it be nice if rather than getting the string, which we're now going to need to parse in some way, wouldn't it be nice if we get an R data structure back? Maybe something like this.

Well, you can. And all you really need to do here is you need to give the LLMs a description of the schema, like exactly what do you want to get back from it. And here I'm saying I want an object. This is a JSON schema. This is kind of JSON, the lingua franca of the web, and so this is what LLMs are pretty good at speaking as well. I want an object which is like a named list. The name is a string and the age is a number.

And now I can use this with `chat_structured()` instead of `chat()` and I get a nice list back. And I can do this to many prompts all at once in parallel using another ellmer function called `parallel_chat_structured()`. And I think this is a really cool little tool.

In fact, I think this is a data science superpower because you can now go from all sorts of unstructured data, not just text, but as I'll show shortly, images and video and audio, you can go from this unstructured data into nice rectangles. And if there's one thing that data scientists are good at, it's working with rectangles.

So here's another little example. Here I've got four images and I'll just give you a little bit of code. I'm going to find all of the files in the `animals` directory. I'm going to use this `content_image_file()` function. That's how you tell ellmer you want to send an image to the LLMs. I'm going to say what I want back. I want the animal and the background color, and then I'm going to call that same function again.

And again, there's a little bit of stochasticity there. Like if I call this four times, I get four slightly different answers. But when you look at how they vary, this is kind of fair. Like what animal would you say this is? I think kitten and cat are both valid answers. What's the background? Well, I mean, it's kind of a beige gray.

So again, you're not going to get reliable, 100% reliable answers, but I think the problem here is that we have not been clear enough with exactly what we want. And I think the other thing that's interesting here is that once you've got that rectangular data frame, now you can use all of your statistical tools with it. And statistical tools don't assume that the data is measured without error. That assumption that there's going to be mistakes and variation and differences there is fundamentally baked into statistics. And I think this combination of structured data extraction and statistical modeling is super, super powerful.

But of course, you're going to really want to think about that. You're going to think about, like, is this the right prompt? Am I getting the right examples for that? If you want to do that in the LLM world, that's called evaluating your LLM. And Simon Couch, my colleague, has been working on the bidles package if you want to make that a little bit easier. Simon's on the tidymodels team, and so the goal is to really bring what we know about evaluating statistical modeling, combine that with the state of the art of evaluating LLMs, and to give you something that's well principled and well thought out.

The next thing I want to talk about is tool calling, and I want to illustrate that with a problem. Another thing that LLMs are bad at. If you asked an LLM what day it is today, best case scenario, it's going to say, “I don't know.” If you ask this of ChatGPT, it actually just makes up a date, which is not very reassuring.

And LLMs can't do anything, right? They're stuck in a box. You can't say, “Hey LLM, delete the CSV files in my directory.” And we can get around both of these limitations by using these things called tools.

And a tool is actually something that's really simple. It's just a function along with some metadata. So I'm obviously going to write R functions. You can write them in any language. And then you're going to provide a little bit of metadata to tell the LLM when it might want to use that tool.

So for example, I can create a tool. This tool I've called `today`. It's going to call `Sys.Date()`, which gives you today's date in R. I'm going to say what it does and I'm going to say what arguments it takes, which in this case is none. And now that I've empowered my chat, I can ask it, “What day is it today?” and it can tell me.

And when you look at this, you might be a little surprised. Like, is Anthropic running R on their servers? That would be, I mean, that would be cool, but certainly a little surprising. That's not actually how tool calls work.

So when you send a request to the LLM, the LLM is going to be like, “Oh, okay, I recognize that I need to call this tool,” and it's going to send that information back to you. That's going to get intercepted by ellmer, and ellmer is going to call the tool and return the result back. Now the LLM has all the information it needs to answer your original query.

So the neat thing about this is because the code is running on your computer, you can do anything that you can do on your computer. So one thing you could do, for example, is to give the LLM kind of traditional computing powers. I could give it the power to multiply two numbers together. And now if I ask it to multiply two large numbers together, it can do that correctly because it's going to use that tool.

And indeed, if you ask many of these LLMs on their websites to do these things, they'll just write a little bit of JavaScript code because this is just another tool that they can use to answer the questions. And the models have been trained to know, specifically the ones they kind of present on their websites, like, don't try and do this stuff yourself, write a little program to do it.

That brings me to one of the most powerful things you can do with tools, and that's to create an agent. So if you've read anything about AI on the internet lately, you've probably heard the term agent or agentic a million times, and you probably still have no sense of exactly what an agent is. But it turns out if you know what a tool is, and that's just a function plus some metadata, it's really easy to explain what an agent is because an agent is just a chatbot that's been empowered with two tools, one that can read the state of the world and one that can write the state of the world.

So let's make an agent. I'm going to give my chatbot the ability to list all of the files in the current directory, and I'm going to give it the ability to delete files.

And now I can say, hey, delete all the CSV files in the current directory. It's going to say, well, okay, to do that I'm going to need to find out what files are in the current directory. So it requests that elmer calls `ls`. elmer is going to return the results back to the LLM.

It's going to say, okay, I found two CSV files, A and B. I'm going to delete those. It's going to send that tool call request back to elmer. elmer is going to delete the files, and now it's deleted those files on my computer.

And hopefully when you look at this, you're like, Hadley, what on earth are you thinking? You have just empowered an LLM, which is notoriously unreliable, to delete files on your computer. And certainly you can put a few guardrails around it, and there are some built in to the LLMs if you ask it to, like, delete all the files on your computer. The model itself is going to be like, that's a bad idea, I'm not going to do that.

But basically this is the state of security today with agents. It's the YOLO model. Agents are interesting because they offer so much potential, right? You can empower an LLM to do anything—and so much danger. Like, you've now empowered an LLM to do anything. And it's going to take us, I think, collectively quite some time to figure out how to do this safely.

So that brings me to my third topic, which is using LLMs to code. I want to first center you into what the main techniques for using LLMs to code are. Hopefully you've seen many of these before.

The first one is kind of the most basic. You just go into chatgpt.com and say, hey, give me a function that does blah, or I need to write some R code that solves this problem. That's kind of fine, but you're constantly copying and pasting back and forth. This is kind of like the old days, pre-R Markdown, where you're copying and pasting the results from Excel into your Word document and something changes, constantly copying things back and forth, and it's very, very easy to get out of sync.

So now most modern IDEs are starting to bring in AI tooling through either inline autocomplete. So that's just when you'll start typing and the LLM, helpfully sometimes and not so helpfully most of the time, suggests finishing your thought. I think one of the skills of programming today is being able to ignore that when it's bad and accept it when it's good.

You can also have chat that's inside your IDE. This is just sort of a convenience. It's exactly the same thing as chatting with ChatGPT, but you don't have to copy things back and forth. You can just kind of click a button and the chat knows more about what you're doing because it can see what you're working on.

And then finally, kind of the newest trend is agentic coding. This is things like Cursor or Claude Code, where the LLM is just going to go off and do a bunch of work. It's going to write some code, it might write some tests, run those tests and iterate, iterate for a little while.

And so I want to talk about—there's lots of ways in which LLMs do pretty useless and horrible things when coding, but I want to kind of talk about the things that I think are clear wins, and there are two. And the first clear win, I think, are translations. So whenever there's all of the information the LLM kind of needs there, it just needs to be expressed in a different form, they tend to do pretty well. So if you can really accurately write in pseudocode what you're trying to do, LLMs are going to turn that into code in any language pretty reliably.

One thing I use it for: often websites give you a curl command that you run on the console. You can ask an LLM to translate that to httr2 code. Or you can convert your LaTeX docs to Quarto. You can convert your SQL to dplyr. You can convert your SAS to R code. You can convert your words to regular expressions. Many of these things, it's going to get correct a lot of the time, and even when it doesn't, just having that first shot of a translation can be really, really useful.

And I want to finish with one kind of cool example that my colleague George came up with. So I'm going to take a screenshot of this Shiny app that George drew, and I'm going to pop open Positron chat, and I'm going to drag the screenshot in, and I'm going to be like, please—oops—please make this into a Shiny app. And actually I need to stop running the Shiny app I was running earlier, so let's do that first. Okay, please make this into a Shiny app.

And it's certainly writing Shiny code much faster than I can write Shiny code. Is it any good? Well, we'll find out in a couple of seconds. So now I'm just going to click run. I'm going to see the Shiny app.

It's not done a very good job, actually. So this is one of these stochasticity things—it's certainly done better in the past—but you can see it's got the basic idea of the Shiny app, right? It's got the variable, it's got the distribution. The distribution's not very useful because it only offers one thing. So we could say, let's go back to my chat and be like, could you add boxplot plus frequency polygon plus density plot?

One thing I particularly like about LLMs is I don't have to worry about correcting my spelling mistakes so I don't look like an idiot. Let's see how it does. I'm just going to quickly go back and cancel that Shiny app. Go back to my chat.

Okay, well that's not very useful. Let's try again. Just write it down. Oh, I think the problem is I had this edit mode on, which I didn't want. Let's see.

Okay, there we go. It's churning away. Let's see how it's done. It's done a pretty good job for a first pass.

And that kind of brings me to the other area where I think LLMs give you a clear win, which, I mean, maybe this is not the best name, but I kind of think of this as lowering activation energy, where you can just do something very, very quickly. It might not be super correct or perfect, but it gives you something. Like maybe that's a quick demo or prototype that you can kind of look at and be like, oh, okay, this is cool, or that's not cool. Gives you some immediate feedback.

Or maybe it's something that's just so awful you feel compelled to fix this. This is something that I find useful for writing. Like, I'll ask it to write about something not because I think it's going to do a good job, but because I know it's going to do a bad job and then I feel compelled to correct it.

This kind of reminds me of one of my strategies back in the old day of the R-help mailing list. Like, you know, sometimes you ask a question and it's just crickets. Like no one cares to answer. So instead of asking a question, you just state something confidently, and you know if you're wrong, someone will dive in and correct you.

The other thing I've been using it for lately is, I've been working on testthat. There are issues there that have been lingering for four or sometimes longer years because I'm like, oh, this is going to be a lot of work. And so I've just been throwing Claude Code at it and just like, take a stab. And sometimes it comes up with an answer and I'm like, oh, that problem actually wasn't that hard after all. This has all been in my head this whole time.

Also super great if you're working in an unfamiliar area, whether that's a new programming language or a new package or a new domain. You know, LLMs get you good enough to be dangerous, for better or worse, very, very quickly. And Claude actually came up with a pretty good summary of this, which is, I think LLMs can make the cost of trying so low that you attempt things you'd normally postpone, avoid, or never get around to.

And I think this is a pretty compelling use case. Like, you're not going to want to trust everything it produces, but you've gotten unstuck, you're moving forward. Sure, it's going to make mistakes, but you're going to learn from those.

So, going to sum up, I feel like you can't really give a talk about LLMs without talking about some of the many, many, many concerns. I think the first kind of concern is the cost of inequality of access. I will say, I'd really encourage you to sign up for an API key, put $5 on it, and just see how far that takes you, because it takes you a surprisingly long amount. The LLMs are getting cheaper and cheaper and cheaper, and you can do quite a lot of cool stuff for only $5.

Also, fortunately, Google's Gemini model is kind of in a distant third place, and so Google is just spending cash like anything to try and make it popular, and that means it's got a very generous free tier right now, so you should take advantage of it. By and large, I think local models are not worth it.

They can be in general, but if you're just getting started with LLMs, start with something that's much more likely to give you positive results, which is Anthropic, OpenAI, or Gemini.

I think another concern: I genuinely believe you should care about the environment, you should worry about climate change, you should think about how much water and electricity you're using. But if you've flown on a plane in the last 12 months, that just blows away by orders of magnitude any environmental impact of your GPT usage.

So while I think it kind of makes sense—we need to think about this on a societal level—the actual impact of an individual ChatGPT query is very, very small, and you should be thinking about other ways to save water, power.

Also lots of concerns about data privacy around LLMs. I think this is surprisingly something that affects you more as an individual. If you're in a large company, basically every large company, all of their data already lives on Azure or GCP or AWS. Like all of the data is already in the cloud. All the LLM models are running in the same cloud.

Most large enterprises do not have these concerns because basically these big companies already technically have access to all of their data, but there's lots of protection in place to make sure it's not misused. So something you should think about as an individual. Certainly if you are working with any confidential data, you need to be very, very cautious about sending it to these models, but most businesses can negotiate contracts with these providers that ensure that your data is not going to be used to train future models.

Finally, the biggest concern I have, which I don't have a good answer for, is like evil billionaires. I feel like I'm becoming increasingly radicalized that billionaires shouldn't exist, but definitely a concern.

So again, to kind of come back to my first point, if you are feeling disempowered or out of control or you don't understand how AI and LLMs are going to affect your future life, I'd really encourage you to just do one little thing, do one little experiment that helps you kind of understand what's going on. I think you'll find that empowering.

I think you'll learn that while there's lots of hype around models replacing data scientists and software engineers, we're a very, very long way from that happening in practice. They're very good at some things. They can be very useful and empowering tools, but it's a long way from replacing our jobs.

The other thing I will say that I'm a little tempted to do is a little “the best defense is a strong offense.” And really, if you're worried about your job being replaced by AI, it feels like managers are way more vulnerable to being replaced by AI because so much of what a manager does is just summarize the information that they receive from multiple channels and report it out. So feel free to go on the attack at people higher up in your company.

So in summary, I kind of showed you three areas where I think LLMs are kind of particularly interesting and empowering today. Use structured data to turn unstructured data—text, images, audio, video—into rectangles, then you can apply all of your rectangle skills that you already have.

Tools are a really neat way to extend the capabilities of LLMs. Tools are just functions plus metadata. You already know how to write functions. You can now extend LLMs to do whatever you want, including creating agents that do really dangerous and stupid things.

And then finally, LLMs are sometimes super amazing at coding, sometimes super terrible at coding, but I think the two areas where they give the clearest wins today are translations. Like whenever you've expressed an idea clearly in one language or one image, you can translate that to another tool. And lowering the activation energy, giving you the ability to experiment, to try out, to expand into new areas where you don't know so much about. Thank you.

All right, so to handle some Q&A, go ahead, scan that code, enter useR2025 or 25 rather, and we'll get some questions queued up for Hadley.

While we're going there, I wanted to ask you your thoughts on this idea that LLMs are a model that are a point in time. And so if you ask Claude or you ask ChatGPT or any of these other models to write some R code, you will get our, dare I say, old-fashioned pipe and not the new base R pipe. So as somebody who thinks about leaky buckets and httr2, as a developer writing code, how then do you think about these LLMs to be able to use new code despite not ever having seen or had access to that code?

Yeah, so I think the solution to that, which is the solution to many LLM-related things, is giving them the right tools. And one of the tools that Simon and Garrick have been working on is this tool called btw. And what this basically does is enables an LLM to read R documentation.

And so now we can read the docs, the latest version of everything. I think this is super, you know, this is the way forward: by providing it additional context, we can steer the LLM towards what we're doing today.

I do think it is kind of interesting to think about how we develop new APIs in the future when the models are going to be so much better at generating code for the old things. Like, are we going to be kind of stuck in this moment today where we're just using the same tools for the next 100 years? But hopefully using LLM tools to give it additional context, I think, is hopefully the way forward.

All right, great. A couple of questions from the Wooclap. Did you make the art in the presentation with an LLM?

Yes. I am not an oil painter and there's no way it would make sense for me to hire an oil painter to make custom art for all of these.

One of the other things I do sort of worry about is how does this impact artists in the world that we can create art so easily? And my philosophy is, again, there's no way I would have hired an artist for this. This replaces my use of royalty-free stock photography, but I really do encourage you all to go out and buy art made by real people. I think that is a valuable thing to do.

But we could also ask the audience about how well the likeness is. I mean, is this Hadley or no?

So one of the other questions was about, as a developer, what is one of the hardest challenges that you find with developing with LLMs?

I think the hardest challenge with programming with LLMs is still one of the hardest challenges that I face in general with programming: once you've got a solution that works, it's so easy to accept that without looking at it and thinking about, does this actually work or does it just work for this little toy example that I'm testing it with? And that kind of premature fixation on a solution, I think LLMs kind of make that worse because it makes it so easy to get the first solution.

So as I said, I've been using Claude Code with testthat. I've been trying it out on problems that I thought would be really hard. Some of them it reveals are really easy. Some of them it creates a solution that looks really easy but is in fact wrong, and it's really tempting to just kind of say, “Oh look, it looks good, let's merge it.”

But I really do feel like that's a problem for me in general. Once I get in that groove of like, “Oh yeah, I'm closing issues, bam, bam, bam, bam,” being able to take a step back and say, “Is this actually right or did I just close this issue because I want it to be closed?”

This is particularly—and my team at Posit knows this—if I'm actively working on a project and it has 25 issues, which is one page of issues on GitHub, if you file issue number 26, they will often get terminated with extreme prejudice because I want all the issues to stay on one page.

Thank you. So there's another question and it relates back to the first point about this sort of snapshot in time. What are your thoughts on the future of R compared to Python given the ubiquity that we see Python code littered in these LLMs?

Yeah, so obviously there's a lot more Python code in the world than there is R code. At the same time, only a small fraction of that Python code is about data science. And I think there's enough R code in the world that LLMs can do a pretty good job of generating it. So my kind of sense is that overall LLMs are kind of a net win for R.

And I think if you are in an environment where people are like, “Why are you using R?”

Like, you should switch to Python, the argument you should come back to them with is like, we're in a post-language world. Like, LLMs are going to translate between these two. And I don't 100% believe that myself, but I think that's a compelling argument, because I don't believe you should be switching to Python. Like, I don't think the entire world needs to use a single general-purpose programming language.

I think it totally makes sense for communities to use smaller, more specialized tools for specialized tasks. So if you're getting this kind of ridiculous ask to move from R to Python, then you can give this somewhat ridiculous answer back: We're living in a post-language world.

Yeah, everyone's a polyglot. All right, great. Last question then. What is your advice for young people or middle-aged and beyond people that are in the audience learning and how we learn in the age of LLMs?

How does a computer scientist learn? How does a person coming to this conference want to learn in an age of the chatbot that you showed wrote a working Shiny app? What's your sense on that?

Yeah, I will say, while I feel pretty confident that data scientists and software engineers will be around for a long time to come, I also really, really, really want to believe that's true, so I don't know if I 100% trust my own judgment. So I do feel like as a hedge you should be learning a trade as well. Like, learn plumbing or electricity or make sure you're doing something with your hands just in case I'm wrong.

But that said, I think that the main thing is engage with LLMs. I'm pretty confident they can make you a better programmer, they can make you a data scientist. It's not something you can just start using them and magically you're going to be better at using LLMs effectively. It's a new skill that you have to learn, and I think you have to invest in that.

I 100% understand that people have all sorts of objections, ethical and moral, to using these things, and those objections make total sense to me, but at the same time the world is changing, and if your attitude is just to be like, “AI, no,” then you're going to get left behind.

And I think you have to engage, and I think if you do engage, you will find places where you're like, “Oh, this is really cool. This is going to save me time.” Not everywhere; it's also going to cost you some time. It's not going to make you a 10 times better programmer, but it might make you a 10 or a 20% better programmer, and that's a pretty significant improvement.

All right, so Hadley's advice is to go forth and learn to oil paint. All right, so we would like to present you with a gift thanking you for kicking off our session, and join me in thanking Hadley. All right, so as a reminder, the poster session will begin just outside these doors.
