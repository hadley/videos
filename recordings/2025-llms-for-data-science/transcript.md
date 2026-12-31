# LLMs for Data Science

I wanted to start with a little bit of level setting just about LLMs and AI in general. I think one of the things that makes them really hard for me to reason about is they sort of flip on their head things that computers are traditionally good at and things that computers are traditionally bad at.

So, you know, you can ask ChatGPT, the latest ChatGPT, how many Ns are there in unconventional? And usually we expect computers to be pretty good at counting things, but I'm pretty sure there are one, two, three, four Ns in there. Or people have done various experiments asking ChatGPT to multiply large numbers together, and here the color scale is the accuracy, right? Traditionally, computers are pretty good at multiplying numbers together, and LLMs are terrible at it.

But LLMs are also really good at things that computers traditionally could not do. Like I can ask for a limerick about the R programming language, and maybe it's not the best limerick in the world, but it's better than I can do in 15 seconds of thinking. Or write an acrostic about ggplot2. It really turns on its head the things that we're used to computers being good at and the things that we just expect computers can't do.

That said, however, they still might be able to do poetry, but they still cannot do jokes. Why don't data scientists ever go to the beach? Because they are afraid of overfitting their sunscreen and ending up with a collinear tan line. It has all the bits of a joke, but it doesn't quite land.

And I think a really useful term for understanding the state of AI right now is the idea of the jagged frontier, that the difference between things that LLMs can do well and the things that they can't do well is often very, very narrow, and it makes it hard to get a sense of, like, where can I use this tooling? What's it good at?

But today I really want to focus mostly on the things that it is good at, and I'm going to show you across a few areas places where I've had a lot of success. Really useful for brainstorming, like, give me a bunch of ideas. Doesn't matter if a bunch of them are shitty. I'm going to find four or five good ideas and go from there.

Another thing I find profoundly useful is this idea of the blank page problem. Often getting started is really hard. It's often much easier to look at something that's bad and be like, oh, that's wrong, that's wrong, I'll fix that. And so getting an LLM to spew out something that's in the right ballpark can often be a great way to get started as well.

Clearly, they're awesome at rapid prototyping. You can spin up and do experiments very, very quickly, and they're also great at getting rid of boilerplate in your code and your everyday life.

So I think overall the thing that I think is hard is trying to figure out, like, where do we as humans play? What are the things that we are uniquely good at that we want to spend our time on? What are the things we want to hand over to LLMs to do? And what are the things that we're going to use our traditional, you know, things that computers are traditionally good at for?

And my fervent hope is that we will become like data science centaurs. There's this idea of these chess centaurs. I don't know if you've heard this term before, but these teams of humans and AIs playing chess together who do better than any of them individually. So my fervent hope is that we can form this kind of centaur where we have the AI as being like the horse body that can race us as fast as we need to go, but we've still got the human on top directing us to where we need to go.

I will say I tried very hard, but I could not get ChatGPT to generate a correctly proportional horse body for this data scientist, one of AI's great weaknesses today.

And so I'm going to talk about three areas that I think are pretty familiar to you as data scientists where I'm using LLMs, where you probably are too. So coding, super obvious. Writing, a little bit less obvious. And then this general catch-all term that I've called data sciencing, which is not a great category system, but you'll just see a bunch of interesting things.

So I'm going to talk the least about coding because I think this is the most obvious place. Everyone is talking about how to use LLMs to program better, so I want to focus a little less on this.

But I don't want to show you my personal favorite use case for code complete, LLM-powered code complete, and that is this case where I am wanting to create a new section in my document and the LLM fills in the dashes for me. There's just something about this I find so appealing. I'm using literally billions of dollars of technology to complete dashes on a line, and it doesn't even get the right number of dashes, but still super useful and I love it.

On the more practical side, this is a really cool application from one of the folks in my team, George. He was like, let me just try. I'm going to write out an app. I'm just going to sketch it out.

And then I asked—I'm not going to show it now because the Wi-Fi is a little bit flaky—but I asked Claude Sonnet to turn this into a Shiny app, and it just did it. And I think this, to me, is the essence of this: you can take a new technology, for better or worse, something you don't know a lot about, you can make a sketch, and you can turn that into a working app in a matter of minutes. And I think that is so, so, so cool.

I just wanted to use that to say, you know, I write R code. All of the examples I'm going to show you are basically R code. Obviously, you can use other things like Python instead.

If you are using R a lot, Simon Couch on my team has been working on a series of R evals, you know, formal evaluations of which models are doing a good job at generating R code. Currently, Claude Sonnet 3.7's my go-to, but the latest evaluation he did shows that o3 and o4-mini are just edging out there a little bit.

The other last coding thing that I found, I think this has been my biggest LLM-powered win, is this thing which I've tried to draw a picture of. This is encapsulating the leaky token bucket algorithm. Now, how many people have heard of the leaky token bucket? Okay, well, you're lucky because I've never heard of this before.

And I was implementing a new feature in one of my packages, and I just started brainstorming with Claude, like, hey, this is a new feature I want to add. How should I tackle it? And it mentioned this idea of using a leaky token bucket, and I was like, I've never heard of that before, but it turned out to be exactly the thing that I've been looking for, maybe not my whole life, but certainly for a few years.

And just finding that idea—now I think, to me, the weakness of Google was always if you knew the name of something, you could find information about it, but if you didn't know the name of something, terribly, terribly difficult to find it. So now this idea that you can have a conversation with an LLM, find the name of something, and then once you've got the name of that thing, it gives you a tremendous amount of power. You know, that was really useful.

Then I could ask it to sketch out the algorithm for me, also useful, really good because the token bucket algorithm is something that I am terrible at implementing. There's a lot of small details that I am just not good at getting, and I always want to try and just inch my way to the answer, but really, really useful.

So those are a few areas that I have found useful, particularly for images. I've found it really useful, instead of going away and immediately trying to draw a picture, saying, like, ask me questions first, being really explicit about, like, I want to give you more feedback before you get started, can be really useful.

Oh yeah, so this was one—I'll tell you the thing, you know, I'm a long-term R user. The thing I fundamentally do not get about the Python ecosystem is that Python packages do not have cool logos. So it's really, really important in the R community to have a cool hex logo.

So I do a lot of brainstorming for cute logos. And so I give it a pretty short prompt and then say, like, ask me some questions, and there's a little bit of back and forth before it comes up with something. And I think that, I don't know, that seems useful. And then you always get to some point where you're like, hey, can you try and put all the letters inside the hex again? And it's like, no.

And you try many times, it just gets slightly different iterations. Okay, any other last writing prompt or writing ideas folks want to share? Yeah, in the back, Sean.

Something I just remembered that my company does use it for is for summarizing incident reports. So when something's gone terribly wrong, we just list everything out in a Slack channel, and it's like, right, this is what actually happened, this is what went wrong, blah, blah, blah, all that stuff.

Yeah. Yeah, I guess the other writing thing I've used it for: occasionally you get emails where they're either so toxic or just push all your buttons in the wrong way that it's very difficult to read the content of the email without getting emotionally triggered. And so I have also asked ChatGPT to rewrite an email that's been sent to me and be like, “Hey, rewrite this in a more neutral tone so I can actually read that,” and then that's the email I respond to. It's quite useful.

Okay, and so now I wanted to talk about this kind of last data sciencing term. I think one of the things that, as an amateur data scientist, I guess now, I'm really excited about LLMs for is taking all of these types of data that I previously had no kind of handle on and turning them into nice, tidy, rectangular data sets. So that's unstructured text, that's PDFs, that's images, that's video, that's audio. Now you can pretty easily take whatever those are, narrow down a little bit on what you want, and then extract data into rectangles that we're all very used to dealing with.

So I'm going to show you a few demos here, which will hopefully work. Let me just bump up the font a little bit. So the first one is, I'm on the conference committee for Posit Conf. And one of the things that we do a little differently at Posit Conf is when you submit a talk, you don't submit a title and an abstract. You make a one-minute video.

And as someone who reviews talks, that's the best way to get a sense of, is this an interesting topic and an interesting speaker? That one minute of video gives you so much more information than an abstract. On the downside, it's in this video form which we can watch as humans, but it's much harder to analyze.

So this time what I did is I used Gemini—I'm not going to show you that here—but I used Gemini to get a transcript of every single one of the videos. And then what I wanted to do is take all those transcripts and try to figure out, what is this talk about? There's a few buckets at Posit Conf we're particularly interested in, like what's the balance of talks about R and Python? Then we know there's a lot of talks about reporting and Shiny and AI.

So what I'm using here is this structured data extraction, which is a pretty common feature of most foundation models these days, where you give it effectively a JSON schema describing the data that you want. So you don't just get blobs of text, you're going to get a nicely structured JSON output. Here I'm using the ellmer package, which is my package, to do this.

So you can see I've got a talk object. It consists of a summary, which I want to be a two- to four-bullet summary of the talk, and then a bunch of topics. So is it about R or Python or teaching or community? And then give me a few keywords.

So then I'm going to use Google Gemini here, and then I'm going to feed it—let's see if this is going to work—I'm going to feed it all 300-and-something transcripts. Now we cross our fingers and see if this works. Oh, whoops, it's still running the Shiny app I was using earlier. Let's start that again.

So I'm just running my R code. And now it's sending all of those in parallel. I think this is pretty neat. So it's working through all, I guess, 200-and-something, and now I can find out how many tokens I spent. That was a grand cost of 12 cents.

And then I can turn it into a nice data frame if I—oops, I need to do that. And then I can turn it into a nice data frame which tells me for each of these topics, is it a major or minor feature? And then I do a little bit more data manipulation and turn it into a plot. And this is just so useful for us as a program committee to get a sense of what did people actually submit?

So you can see, not too surprisingly, we used to be RStudio Conf, so a lot of talks that majorly feature R, lots of Python, lots of Shiny, quite a bit of AI. It's sort of interesting. I think another good general prompting advice is always give the model some explicit way to opt out if it doesn't know what it's doing. So I gave it this unknown.

Every time I run this, the bar chart looks a little bit different, but that's kind of okay in this case. What I'm mostly interested in overall, on average, how are things looking? So this kind of combination of LLMs, which are stochastic—they give you slightly different responses all the time—and moving into this kind of more statistical mindset where I don't actually care too much about the individual answers, I'm looking more at the averages and the trends, that just feels like a really, really nice pairing to me.

And the ability to just churn through all of this text analysis so quickly, very, very general tools, only really limited by my ability to write good prompts, just feels really, really cool and useful to me.

So I have a couple of other kind of projects that I wanted to show, sort of trying to think around what might data scientists use AI for? Of course, you can write chatbots, everyone's most beloved way of interacting. This chatbot we just made to make it easier for people to learn how to use Shiny. But the idea of taking a chatbot that you've given some additional information to or given some ability to call tools can be really, really amazing.

So one of the coolest applications of this that we had internally: we've been running some AI hackathons to try and just generally get people up to speed on what they can do with our AI. And then our engineering R&D spend got audited for 2022 or something. Can I just switch to that? And so part of that audit meant that everyone had to go back and figure out, what the heck was I working on three years ago?

And so our director of engineering—what's his title? Okay, our director of engineering made this chatbot where we gave it the ability to do some tool calls to GitHub so you could ask it, “Hey, what was I working on in 2023? What were the projects? What were the risks associated with them?” And that kind of, I mean, sort of similar to your story about compliance, that sort of boilerplatey, compliancey thing, it's important, no one really loves to do it, and having an LLM help you is really, really beneficial.

So kind of along those lines, we have another tool called Query Chat. I think as a data scientist, unfortunately dashboards tend to be our kind of bread and butter. And dashboards are great in terms of, here's the important stuff. But if the person looking at the dashboard has some slightly related question that they also want to answer, their only recourse is basically to email you. And you don't want people emailing you asking you for things.

So what if you could make some special-purpose little chatbot that you could slap on the side of any dashboard so that someone looking at it, they're still kind of in the scope of that dashboard, but now they can ask novel questions? So this is just some very old tipping data, but I could say, “Just please show me only smokers.” So you can tell how old this was because the tipping data includes whether the people were smoking in the smoking section of a restaurant or not.

But it goes away, it generates SQL—not super complicated SQL—but then it applies it to the dashboard. So now you've got this customized, filtered view that your stakeholders can be asking and answering their own questions to some extent. It's a little scary, you have to think about how can you protect them from themselves to some extent, but that feels pretty compelling to me. Empowering other people in your organization to answer their own questions in this kind of fairly scoped environment seems like a big, big win to me.

And the last thing I wanted to show you is sort of tools for doing data science yourself.

So I'm going to load in a bunch of data about The Simpsons from a Tidy Tuesday data set, and I'm going to start this—oops, let's open. So you know nothing is more fun than debugging code in front of an audience with one hand.

Okay, here we have Data Bot. So it's going to get started, and I'm going to say, like, hey, just take a look at the data that's loaded in my session. So it's going to go away, it's going to say, like, oh, what are all the data sets you've got loaded? I'm going to take a look at the Simpsons data set.

And then it's prompted to try and really engage with you. Rather than just going off and doing stuff, it's going to say, hey, what do you want to do? Well, let's look at the trends over time.

And so this is generating R code or Python code, if you're so inclined. It's running that code, it's creating plots, it's sending the plots back to the LLM so that they can interpret it. It's creating summary tables, it's interpreting those, and it's just trying to help you do this whole sort of exploratory data analysis cycle of looking at the data, generating questions, writing code to answer those questions, and iterate again and again and again.

I don't see this as being a replacement for the data scientist, but this is something that I think can really help you get up to speed with a new data set very, very quickly.

So I've got just a couple of minutes left, so we won't have any more time for you to chat. I just want to talk again: we've talked a little bit about how, as a data scientist, I think a lot of your job is coding, a lot of your job is writing, and the rest of it is data sciencing. Coding, I think in general we've got a good handle on how you can use LLMs to code. Writing, we're still learning about. Data science, tons and tons of opportunities.

And I just want to finish with a few of the resources that I find most useful for keeping up to date. Simon Willison does a great job of giving you just sort of a vibe check on the latest models. I really enjoy Ethan Mollick's Substack, which is data sciencey but sort of AI in general.

I just started following Hilary Gridley, who gives good advice for using LLMs more generally in the business. And then finally, I love Lynn Cherny's Substack, which is really about weird and whimsical uses of AI and LLMs.

Thank you.
