# Analyzing a TidyTuesday dataset with Posit Assistant

Alright, let's go ahead and get started. I am so excited to announce our lead leader today is Hadley Wickham. Hadley, would you like to introduce yourself really quick?

I am Hadley, and I'm chief scientist at Posit, and I make R packages.

Hadley makes R packages, no big deal. Okay, so Hadley, what are you going to be doing with us today? And would you like to go ahead and share your screen?

So I am going to do a live analysis of this week's TidyTuesday data, which I suspect was influenced by this event. Slight suspicion.

Can everybody tell Hadley if his RStudio screen is big enough? Because it's pretty small to me. Help me out, y'all. Tanzy has zero ideas for cofftalk these days. Are you cofftalked out, Tan?

Yeah, a little bigger won't hurt. So let's go just slightly larger and we'll be good.

Okay, I did make it one bigger, so—

Yes, we're good. We're good.

Cool. I'm going to be using, unusually for me, RStudio to do this because I'm going to be sort of demoing/trying out Posit Assistant because this is something that a bunch of folks at Posit have been working on recently, and I want to kick the tires and see how it goes. But I think what I will show you, many of these ideas are going to apply regardless of what AI assistant you use, but we're going to give it a go and see how it goes.

And so you'll notice the way I'm going to start is I have this `AGENTS.md` file. So this is a file that's going to be used by most coding agents. It's going to be loaded automatically. So this is a good place to put things that you want to apply in your analyses.

And so I'm going to put one thing that I know is going to come up, which is use the nanoparquet package for reading Parquet files. Oops, sorry, Parquet files. I'll talk about what a Parquet file is in a little bit if you haven't heard of them. And then I also promised Gen Z, so please use Gen Z and emoji. So we'll see how that goes.

Okay, now I'm just going to quickly jump over to the TidyTuesday. And to get started, I mean, there's lots of automated ways to get this data, but I'm just going to say, hey, Posit AI, can you please download the data from here and save it as Parquet and create a data dictionary and save it in `AGENTS.md`? Let's see how it does.

Okay, so I'm going to give it permission. So Posit AI has a pretty conservative permission model. It's not going to read anything from the web without your explicit permission. But it tried something that didn't work. It's going to try something else. Now it's got it.

And again, it's going to ask me if it's okay to run R code. That's kind of why we're here today. So I'm just going to say, go for it.

So you can see it's running a bunch of code. What's it doing? It read the tidyverse. It read that CSV file. It's just going to take a quick look at it to make sure.

And then it's going to save it as a Parquet file. So you can now see you've got NZ agriculture Parquet. And then it's going to create a data dictionary, again asking if it can edit this file. And I'm going to say, go for it.

It's not doing a great job of giving me Gen Z. “The dataset is low-key interesting.” Okay. Agriculture production stats, New Zealand, 1985 to 2023 in farm areas. Okay.

So, oops. You might wonder why I used a Parquet file. Do we have any way to do a quick show of hands, Libby?

Yeah, everybody can raise their hand in their—well, actually maybe not in Zoom. People should have reactions.

Yeah, maybe a reaction?

Yeah, let's do a quick thumbs up or raise your hand if you've heard of Parquet files before or used them before.

I'm seeing lots of raised hands. Okay, quite a few.

So I will say I've never used one. I've heard of them obviously, but nope.

So I'd say, like, I think Parquet files are superior to CSV files in just about every possible way, except for one, and that's you can't open it in a text editor and look. And that's because it's a binary file format, which makes it much smaller and generally much faster.

And the other big advantage to CSV files is that CSV files don't really have types of columns. Like you can kind of figure out if it's a number or a string, but there's no real way to record like it's a date or a datetime or a factor. And Parquet files have all of that.

So what I do now whenever I'm doing a data analysis, the first thing I do is create a Parquet file because I know in every subsequent step of the analysis, I'm going to read that in. And I know as a Parquet file, it's going to read in really quickly and it's going to have all of the correct column types. So my factors are going to stay as factors, my dates are going to stay as dates, my datetimes are going to stay as datetimes.

So really recommend doing this. Also great if you're collaborating with anyone using any other language. Every language has tools for reading Parquet files. Python, you can easily stick them into a DuckDB database.

Okay, so I've got my Parquet file. I have got a little data dictionary and again this `AGENTS.md` file. This is going to be given as additional context every single time I use the assistant.

So if I start a new session, I can say, what variables are in the NZ agricultural dataset? And it shouldn't have to do anything to answer this because it's just going to look at that agents file, that memory file, and it can kind of tell me like what's going on.

Okay, really quickly, I'm going to pause for two seconds. Do you happen to be using like AirPods as your sound?

I am.

Can you switch to your computer microphone or something or an external mic and let's see if we can hear you better? You're very gravelly and usually that's AirPod mic sound.

Yeah, give me two seconds and I will pull out my—

Brief intermission. Tan says Hadley can zoom in one more time since we're relying on the text in the assistant and it's a little bit smaller.

Yes, James, that was a—yes, I am a part-time sound engineer, Anika. I have to be. I'm doing lots and lots of editing of videos all the time and I'm like, dang it, we should have addressed sound issues like while we were doing things.

Megan thought I was going to start humming the *Doug* theme song. It's always in my brain, y'all. And now that we're older, nobody recognizes the *Doug* theme anymore.

Okay, new microphone.

Oh my gosh. So much better. Thank you.

Okay, so where were we? So now we've got the data loaded into R. We've put it as a Parquet file. 32 kilobytes, so not dealing with a big dataset. So it's got five variables, low-key, no cap.

What have we got? We've got the year ended June. Oh, this is the real—really, forget this. This is one of the most irritating things about New Zealand. The fiscal year ends in June, which is famously confusing. We've got some agricultural categories. We've got the value, we've got the unit, and we've got the label.

So one of the motivating things about this was, like, used to be when I was growing up, for every human in New Zealand, there are approximately 22 sheep. And now that has radically dropped to about 4.5 sheep. So let's see if we can do a time series of that.

And so one of the suggestions from Posit AI is create a visualization of sheep populations. So let's click on that and see what happens.

Okay, so it's going to run some code to look at various different types of sheep. We've got a lot of very sheep-specific terminology, which now I'm like, do people know what a hogget is? That's very sheep-specific. Anyway, I think a hogget is a sheep that is two years or older. A lamb is less than one. That's just fake. A wether is a male sheep that's been neutered. So you're getting a lot of sheep terminology today.

Okay, from Derek in the chat real quick. Derek says, “I see you're using Claude Sonnet 4.5. When would you switch to Opus?” That's a good question. Not really doing anything heavy-duty, right?

Yeah, that's a good question. Probably for stuff like this, even Haiku is fine. I'm not sure. Like I know for me when I'm programming, I'm just like Opus 4.5 all the time. It's not worth—like for me, I don't really care about the cost, so I'd rather just spend whatever it takes.

But maybe if we see anything squirrely or looking a bit weird, we will try switching to Opus and see if that does any better.

We've got this plot now. Kind of interestingly, I can say, well, add a line. So this is one of these places where like, yes, I do kind of know how to do this in ggplot2, or at least I did at some point, but kind of interestingly, I guess like how old was I when—

And it does—I see. We don't have any yearly data here. So I'm just asking, it's doing a bunch of calculations. Okay, so—

There's the tea. Oh my goodness. Here's the Gen Z slang that was promised.

Yeah, so basically my entire life, the number of sheep in the sheep population in New Zealand has been dropping.

But what I really want to do is also, it’s not just the absolute number of sheep that I think is interesting, it’s the ratio of sheep to people. So let’s see what we can do there.

And I’m going to try and do what I would do when I’m not doing this live, which is I’m just going to type and I’m not going to fix any of my typos because I kind of assume that the LLM will figure it out. So it might be confusing for you as a human, but hopefully the LLM will figure it out. Hopefully.

All right, let’s pause for two seconds for questions. Also, Nick says, “Do we have a Gen Z human in the loop to verify the syntax?” Logan says, “Can confirm.” Thanks for being our resident Gen Z, Logan.

Okay, so Jared asks, “Is that just correlation or is Hadley responsible for depleting the New Zealand sheep population? Is this a causal relationship here?”

Probably not, as far as I know.

Okay, legitimate question. Rob asked, “How many bow ties does Hadley own?”

Not that many. Well, I don’t know, like six bow ties, but I kind of stopped wearing them because I stopped wearing shirts with collars.

Oh, I thought you were going to say you stopped wearing shirts. I was like, questionable choice.

Shirts with collars.

Rob says he owns over 50.

Oh my goodness. So this is interesting. Yeah, the ratio is almost more interesting, but how did it figure out what the population of New Zealand was?

So this is interesting. The code says, “Get New Zealand population data from a reliable source using World Bank, UN data or similar,” but for now it just approximated it. Okay, so it just made up the New Zealand population numbers, and it just made up numbers for some randomly picked sequence of years and then linearly interpolated them.

So this is one of the reasons, you know, AI is super useful for helping you with your data analyses, but it can make some questionable decisions. So let’s say, “Let’s get some real New Zealand population data.”

While we are asking Sonnet to do that, Russ asked, “Can the Posit AI assistant use voice to text so people don’t have to type and you can just dictate and the computer will convert it to text?”

Not yet. I mean, you can use a general dictation tool. So I’m just—what the? Oh, okay, that’s fine. It’s like, “Okay, well, I’m going to try and look for New Zealand population data in the current directory.” Well, it’s not going to find anything, so good luck with that.

And now I forgot. What was the question again? Oh, voice dictation. No, so you can use something built into your computer or some other add-on package.

This is something we’re pretty interested in. Joe Cheng in particular has done some experiments. And it is interesting how using voice changes the way you interact with data. You might have seen my ggplot demo that I did at Posit Conf last year. Definitely interested in doing more of that.

So it seems it’s doing a bunch of work. So let’s just check in. Okay, it looked to see if it could use the wbstats package. Okay, then it just called the World Bank API directly, which is pretty cool.

Whoa, whoa. Wow. So it clearly knew to do that, which is interesting. And then it just got you the little JSON data and parsed it.

It just copied and pasted that into the code, though. So let’s do this a little bit more systematically. How about you write code to save the JSON file and then parse it when you create a Parquet file?

Isabella just put the link to that talk in the chat, by the way, and if you’re watching this later, the link is in the description. Just go check the resources.

Most of what I’ve been doing here is just kind of ephemeral in this chat, but of course, as a data scientist, you want to end up with some reproducible artifacts. So I’m telling it to create this New Zealand population file. And I’m just going to run it because I just want to kind of check what it’s doing. It really loves to put everything—

Anna did put the Wikimedia New Zealand data total population in the chat for us so we can go look at it. Let’s work our way through this. We have a few questions in a row here while you’re working through things. What’s the purpose of the `AGENTS.md` file and what goes in there?

So this is kind of the memory for the agent. This is where you put anything that you want the agent to always know every time you start with a clean chat. So I think there’s two big things here: code style and, I would say, data dictionary.

So it’s like a really involved system prompt?

Yes, it’s exactly a system prompt. It’s added automatically. Obviously Posit AI has a system prompt of its own. This gets combined automatically.

So this is just something that you should be building up as you work with a dataset. I think this is a good place to put your basic data dictionary. You might actually want to put that in the README, now I think about that. Is that something for humans to read as well?

Oops, I forget how you do this in—but then you could say, “Always read README.” Because you can also sort of think about, there’s a sort of balance you want to strike between what information are you giving specifically to the LLM and what information do you want to share with your colleagues as well. And anything that you want to share with another human, you probably want to put that in the README.

So I’m just going to keep this stuff more for agents. When I notice a behavior that annoys me, I’m going to add something to this `AGENTS.md` to try and stop it from doing that thing. So that’s why I said only use comments here.

Well, we have another couple of questions that are along the same line. Daniel asked, “How does Posit AI in RStudio compare with the current Positron AI assistants?” And I think that the answer is that it’s like an amalgamation of Databot and Positron systems.

It’s complicated. They are going to align. They’re going to become the same thing eventually.

The big challenge is Posit AI is basically a consumer product. And what that means is we are going to pick the LLM for you. And we believe that Claude is the best right now, the best LLM for writing R code and doing data science. And we’re going to pick that for you. And we’re going to write all of our tooling to work specifically with Claude.

Now Positron Assistant works inside Positron, which has to get installed inside lots of enterprise customers. And enterprises, big companies, for obvious reasons, don’t want to be sending their data out to some random LLM on the internet. They want to be using their own internal LLM.

And companies have standardized on all sorts of different LLM providers. Sometimes the big ones like Claude and Anthropic, or they’re going through Azure or Databricks or Snowflake or something. Sometimes they’ll pick some total wackadoo thing and they’ve chosen to inflict that on their employees. And Positron Assistant has to work with all of those.

So in the long run, they’re going to come together and just be one tool, but it’s taking a little while to figure out how to do all that.

Okay, well, let’s get back to the code with our last question, which is, “Will all the code generated by Posit Assistant be stored in the session somehow to let somebody review what the agent generated?”

This is a great question that I get every time we talk about this. Where is all of this code that it’s creating in this side panel going? How do you keep track of it?

Yeah, it does not. This is purely ephemeral code. You should treat this in the same way as the code that you type interactively.

So, for example, what I’ve done here is explicitly asked it to save an R file. This is the file that I would then check in to Git. This is the thing that I can start with a clean session, run this, and now I’ve recreated that Parquet file again.

So nothing has changed in the sense of how are you going to record what you’ve discovered in your analysis. You should still be creating R files and QMDs or R Markdown files. That’s still your responsibility. And I think it still makes sense to be starting clean sessions again to ensure that you do have all that information tracked correctly.

So instead of you putting the code in an R file, it’s an agent putting it in the R file. And for anybody who wasn’t here in the very beginning, it did ask Hadley’s permission to do that. It was like, “Hey, can I write R code?” And Hadley was like, “Yes, you can write R code.”

Okay, next set of questions.

Yeah, and so since I’ve restarted this session, it’s going to do this again. It’s going to ask me for permission again. I think currently it’s always asking you for permission and you’re just like, “Go ahead and do it, I trust you.” That’s something we still need to, I think, do better at.

But again, like everything I do in this, like everything I learn, I want to record this somewhere. So now my data dictionary has been updated. I've got this Parquet file. I've got the source, I've got the description, I've got the column types. I've got this key context, which I think is important. And then I've got this New Zealand population dataset.

So now again, I think good practice, I'm always restarting my R session, restarting my chat session, and now I can say, create a plot that shows how the ratio of sheep to people was. So you can see, because I said in the `AGENTS.md` there's a data dictionary in the `README.md`, it knows to do that. It's going to—okay, I'm going to start by reading the README, always a good sign. Then it's going to look for sheep data again. Let's pick total sheep.

It's done. It's run a bunch of code and it's created this plot. Now again, this plot is ephemeral. You should think of this chat pane like you're typing something in the console. If I want to keep this, I should say, okay, make me a Quarto report about this. It's going to give me a report. It kind of offers the sections and I'm just going to say go for it.

It's going to slap. That's good.

Are you open to a pause to ask more questions?

Yeah, let's do it.

Okay, so we have some questions that have come in, mostly about Posit Assistant. One is from David: Does Posit Assistant also support skills files?

I can't remember off the top of my head. I think either it does or it will do in the near future because it is skills files. So skills files, basically the idea is instead of dumping absolutely everything into one giant agents file, you can kind of say—well, you could basically say the skills work something like that: if you need to know how to do a linear regression, need linear regression by—

And then Posit AI will only read that if you need to do a linear regression. That's basically, in a nutshell, how skills—that's all skills is. It's kind of like a reference to a Markdown file that will get read on demand.

Okay, perfect. Megan asked, were we always able to add `AGENTS.md` in Positron too?

I mean, always—yes, always in the scheme of AI, that's like a month. Yes, this has always been true.

So much is changing so quickly in the world of AI assistants that always is maybe a few weeks ago when things started. So another one is from Becca: Did Hadley choose the name agents, like `AGENTS.md`, or does each session have an agents file similar to having a README?

So `AGENTS.md`, this is kind of a—I'm kind of blanking on the convention. This is a convention that lots of different AI agents will look in. So Posit Assistant definitely will. I think if you use Claude Code in the terminal, it will also look there. If you use Codex or Gemini, a lot of these other ones are standardizing on this `AGENTS.md` file because for a while, you know, a long, long time ago in AI times, we were ending up—it looked like you'd have a `CLAUDE.md`, a `GEMINI.md`, a `CODEX.md`, and then people decided that that was ridiculous and we should just have one kind of MD.

But I do think this idea of telling it to read your README is a good principle because if the README is aimed for humans, most of that context you want the agent to have as well. And I think one of the things that LLMs make us do more of that is good for us and we always should have been doing more is writing down more of these assumptions, being very clear, so when we're both working with, you know, our AI collaborators and our human collaborators, everyone knows what we're talking about, we're all on the same page.

Yeah, okay, great. We have so many more questions, but let's go forward in our code just a little bit and then we'll stop and do some more questions.

So let's fix one thing that drives me bonkers about AI-generated code, which is—okay, so this is the type of thing you can put in your agents file, your pet peeves. And now I can say fix the thing. And then hopefully this will be like, yep, okay. So it's going to propose a change and it's going to delete that. Thank you. It's also nice, it's always going to apologize for screwing up even if it didn't do anything wrong.

That's—okay, so I've got this QMD. Now again, this is the thing that's going to persist over time. I don't love the fact that it's added all of this text, but I do like the fact that it's talked about the data sources. The data prep was pretty simple. It extracted the sheep data, aligned it with population data, which is interesting. It made this decision to add one, which is probably—maybe you should be really taking the kind of middle, do some kind of linear interpolation. I don't think that's going to change the message overall, so I'm not going to care about that.

Is any of the stuff that I put in this report in Gen Z speak, or is it only what it's returning to you in the chat?

Oh, interesting. I don't think it is.

I'm just curious.

I don't see any no caps. I don't see any fires.

Okay. That's disappointing.

I think what happened, however, is you'll see that if we scroll up here—oh, okay, it used a skill. So it must support skills because there are some baked-in skills. And one of those skills is the Quarto report skill. And I suspect all of this skill probably says something about the language. Let's see if I can—

So this is the skill used for creating reports. And I bet—oh, that's a bug. It doesn't show the whole thing. It just does the dot dot dot anyway. So I bet there's something in there, but we can kind of override that by being more explicit.

Okay, while we are pausing for a ridiculous, unhinged reason, let's ask some more questions. And also, hey, Garrick. Garrick's in the chat. Garrick Aden-Buie. Okay, let's hop over and check out what we've got. Noor had asked, can Posit Assistant create an renv as well? So would you use an R environment, renv, with Posit Assistant?

That's a good question. I would imagine it could. I'm just going to tell it to use Gen Z dplyr too, so we've got a fully Gen Z-compliant report. So I don't know. We'll let it finish creating this report, but I bet if you use—

Oh my goodness. Okay, I'm just going to redo the report. Oh, it didn't. I need something. You need to install—Gen Z dplyr is not part of my day-to-day workload and is—

It's not?

It's not. It's not part of the tidyverse.

Isabella's cat entered the chat.

Oh my gosh. Oh no, okay. Well, it's failed. AI has failed.

Oh, it's okay. It's still in beta.

Well, this is, I mean, and this is a good reason as to why using Git with these AI assistants is so important because I've got no way to roll back to a version that worked. But let's actually—oops. Let's roll back to—so maybe it can, it's going to have a go at converting it back, but it's not like rolling it back in time. It's translated dplyr to Gen Z dplyr and now it's translating Gen Z dplyr back to dplyr. So you can imagine how errors are going to potentially propagate.

Propagate, yeah, for sure. Okay. Well, Brent had asked, is Claude also the best for Python code? What a good question. I think Isabella tried to answer this one in the chat, but I would love to hear from everybody what they think is the best for each of the languages that they use. Hadley, do you have any—

I don't know if it's best, but I don't know, I have strong opinions about R code. I do not have strong opinions about Python code. I'm sure it's good enough. I'm sure it's really good. I'm sure it's fine.

I find it's fine. I find both Claude and GPT are pretty good at writing Python code. I find that Claude is probably better at writing R code than GPT, though.

Okay, Tony had asked, if you add a behavior or a requirement to `AGENTS.md`, does it take on the fly as you continue prompting or do you need to restart or refresh something at some point in order for it to reabsorb the stuff that you've added to `AGENTS.md`? And I love this question because I have the same one.

So we actually kind of saw an example of that because remember I changed the agents file to say do not use this and then in the same chat session I said fix the theme. And you can see, I literally saw the memory file—I'm gaslighting Posit AI here, right? Because at the time it wrote this code, it didn't know I didn't want it to use `theme_minimal()`.

But because the agents file kind of gets reinjected at the very top of the chat history as part of the system prompt every single time, it feels bad for messing up. So yeah, you do not need to restart the chat. But obviously it's only this agents file—it isn't going to reread the README every time, so you'd probably have to ask it to do that, or it might figure that out if there's a dataset.

Okay, great.

We have one more question from Anna, but I think that it will move us forward in our code because she had asked, like, what if you asked the agent why something happened? Like, why did that ratio fall off? Because she was saying, my guess is that, like, would it look on the internet? Would it go try to Google why did the ratio fall off?

I'm going to give you my prediction, and then we'll see what it does. I think it's just going to guess. It's going to use its kind of background knowledge—it’s going to hallucinate an answer. And we're not really going to know which is which, but let's ask it. But it's not going to write Bayesian code to do a whole causal analysis for us, probably. And we don't have the data for that, so let's see.

Okay, well, it's a good place to start. Like, is it because the sheep population decreased or the human population increased? So it's sticking to the data, we think, at this point.

So yeah, it's sticking to the data here. It's digging into the data, and then it says, “Look at key years.” And it just picked 1982, 1985, 192000, and 2025. I've got no idea why it picked those years. Not evenly spaced. Very not evenly spaced. And then it tells me that the 1980s were a turning point.

Okay. It's doing some peak. Okay, now it's giving me some speculation. Economic reforms. Okay, now this is like, is my New Zealand historical knowledge of sheep agriculture up to this? I think that's correct. I know that, yeah, New Zealand agriculture used to be heavily subsidized by the government, and then they dropped those subsidies in favor of more free-market economics. I have no information about the global wool market.

Okay, well, this is a question. Dairy confusion and land use changes. This seems a little implausible to me because sheep are fine on steep hills. So most of the sheep country in New Zealand are pretty steep hills, and you can't put cows on steep hills. So I'm skeptical about this, but again, you know, no expert.

But I could say, yeah, okay, so let's see if we've got some data here. Look at the dairy cattle numbers to see if they rose as sheep fell.

I think it's important to point out as we're going through this that if you did not know how to code in R, you would not be able to filter through and quickly look back at the code that Posit Assistant is writing and tell whether or not it's BS. And so whenever somebody asks me, like, “Do I still need to know how to code?” I always say yes, because even if you are using an LLM, you have to be like you're training an intern right now. You're training a wildly talented intern who is just super unhinged and chaotic, and you still have to look at everything that they do.

I figured I would ask your opinion on that, Hadley. Do you still need to know how to code in 2027?

Just on the unhinged intern, like, yes, this is an unhinged intern, that thing. This is not literally the smoking gun. This is showing that there are lots more. Does using caps lock increase the likelihood that the LLM is going to listen to your `agents.md` file? No, there's a lot of mythology around this.

People have said, like, “If you use a double Y axis, I will fine you $200.” There's all this mythology around—

Oh my gosh, like, do LLMs have loss aversion?

Yeah, well, good luck trying to use a double axis in ggplot anyway. It's built to stop you.

I know. It's built to stop you, and it still did it. Anika was saying, “I'm enjoying Hadley's sheep knowledge.” Me too.

Who knew? Who knew I had so much sheep knowledge? I have secret cattle knowledge too because my family owns a cattle ranch. See, there's another. Another. Doesn't want to be fined $200.

People have done it. You can also do the opposite. Like David says, “Caps lock does not make a difference to the AI, but it sure feels better to use them sometimes.”

Yep.

Yeah, I'm not convinced it doesn't make a difference because it is like this shouting and, you know, LLMs are trained on human knowledge. There was a—I don't know if I can—what's this? It's like Max—

Oh, we're going to fine Russ at least $200 for his sheep pun.

I can't remember. I'm blanking on his name. He's Max, and he has an AI blog.

Oh my gosh, Isabella just pointed out that the subtext on the graph says, “Sheep really said it's giving dairy and dipped.” Oh my goodness.

You got Gen Z in your chart.

And I put an emoji in the chart label. I love it. Skull emoji. And the fact that the emoji works like that—that was like Thomas Pedersen spent literally a year of his life on the entire font stack to make that possible.

Really? Thank you, Thomas Pedersen. You're the best.

But also, yeah, now that we've got rid of the double Y axis, that imaginary crossing point no longer exists. And you can kind of see, like, yeah, I mean, yes, there was a rise in the number of dairy cattle, but nowhere near enough for that to be explanatory.

In the context of millions of animals.

So I wanted to do a quick shout-out because John in the chat had given a shout-out to Jenny Richmond, who submitted this dataset. If you do not know John Harmon, John Harmon is the one who is doing all the stuff behind the scenes, making the TidyTuesday repo work and what it is. He does a massive amount of work. Huge round of applause in the chat and the internet in general for John and all the work that he does.

Jenny Richmond has submitted so many datasets to TidyTuesday. She might have the record number of times I've seen the same name come up as a curator. So thank you so much to Jenny. Also, Jenny's just a delight. If you get to talk to her and meet her, do that because she's amazing and fun. And she is also in New Zealand, so super, super close-to-home data for her.

And then I wanted to also let you guys know that we're actually going to have John Harmon here with us at the Data Science Lab. He is going to be here on March 10th talking about how to submit a TidyTuesday dataset. He put together some curation functions for TidyTuesday so it's so much easier to submit now. We're all going to get together and submit datasets after that, y'all, right?

Okay, back to you, Hadley. And I had a question in the chat from Russ that was like, could Hadley have done this faster without an LLM? What do you think?

This is the blog. I'll just Slack that to you as well so you can share it. But this is an interesting experiment with all these ways of offering a tip. I think there's a bunch of threads further down. Yeah, like threatening to kill it, give it COVID-19, make it gain weight, fire it. It turns out these mostly don't do anything, but it's a fun analysis.

I love it. Oh, and also John wanted to point out there are people, obviously, who have submitted way more. Tom Mock started TidyTuesday. John does a billion of them. And then also Tracy Teal. So obviously, you know, we have internal contributors and outside contributors. We're so thankful for all the work that all of you do.

So yeah, in this case, could I have done this faster with an LLM? Probably. I just wanted to show you one case. I did another TidyTuesday—

Your screen dimmed a little bit. Oh wait, it's come back. There we go.

Oh, that's weird. I looked at the previous TidyTuesday, which is the astronomy picture of the day. And one of the things I did with it is a clustering, a text clustering on the image descriptions. And I could have figured this out eventually, but just getting something that really, really quickly gave me the results without me having to remember all the details of how do I use tidytext to do text clustering, that was super, super appealing.

And the other thing I did, I think—so I just want to show, it chooses the number of clusters.

And as a reminder, this is last week's analysis, right?

Oh, this is a couple of weeks ago now. But when you do cluster analysis, right, you have to choose the number of clusters. And there's a bunch of heuristics. But I think whenever you do cluster analysis, you want to do a little bit of experimenting. Like, are my results robust to different numbers of clusters? And so what I did, I was like, okay, well, make me a Shiny app that lets me explore that.

This is one of my favorite uses for Shiny apps, y'all. I make apps all the time that let me step through something and look at it. Like one time I was doing a little project where I was classifying Bluesky posts.

And so I was like, I'm going to pre-classify these with an LLM, and then I want to build a Shiny app and have the Shiny app feed me each one and tell me what it had assigned it, and then I can decide whether or not it was something. I was trying to classify replies versus posts, basically. Just really basic stuff just to see if I could do it.

It was amazing. And like the ability to write a Shiny app like this in like two or three minutes, this is really cool. Like yes, I could have written this Shiny app. I probably never would have before because it would have felt like the cost-benefit tradeoff wasn't there.

But now, like, just give it a go, and with an LLM, like it's not a super complicated Shiny app, and that's fine. And it's a throwaway, so it doesn't have to be pretty. James Wade's talk at Posit Conf last year was about this, like throwaway Shiny apps, why you should build them and throw them away.

Yeah, and because the cost of like writing a bunch of R code is now much cheaper than it ever was before. Yeah, do it.

And that reminds me of the question we got to earlier, where it was asked earlier that I don't think I answered, which is like, does it still make sense to learn how to code in 2026?

Yeah, Ben had asked that again in the chat. Like, I want to hear Hadley's answer to that.

And I want to say, like, yes, I think understanding code is still really important. I do think the tradeoff between the ability to read code and ability to write code has changed because now we can like generate so much code quickly with an LLM. Like your ability to read that code quickly, figure out, understand what it's doing and if it's the right thing, and then either like make small tweaks by hand or tell the LLM to fix it. But if you don't know what it's doing, that just seems like such a dangerous place to be in.

Like if you don't have some sense of like, you still, to do a good cluster analysis, you still need to understand like, oh, actually the number of clusters is really important. And there's no magic way to figure out the correct number of clusters. So you have to know like the LLM will just give you some decent answer. You need to go and interrogate that further.

So still that like subject matter knowledge, that ability to read code, that ability to like go in—let's see if I can quickly switch back. Like you still want to create these datasets, and the ability to like go in there and actually modify them directly is super important because being able to type a one instead of a two there, like that's much lower effort than saying to the LLM, hey, can you please go to this specific plot and make this change for me?

Like if you know exactly, like one of the advantages of code is that it's like precise language. And LLMs are great at going from your vague human language to this precise code language. But if you already know, if you already have that precision in mind, trying to tell an LLM what to do in human language to make a precise change, that's just inefficient.

So I think like code is still important, but your ability to write code, I think, is less important than it used to be. Your ability to read code is still more important, and your ability to like ask good questions, like even more important.

I will say we have two minutes left, and I would love to end with just like one more philosophical question from Ben because I've been thinking about this a lot, which is: if one of the best ways to learn how to read code is to write code, what's going to happen if we're writing it less?

Yeah, I don't know. Like one of the things, like we're going to have to learn new ways, make new tools, new ways of doing this. I think one of the things that's always intrigued me, I read this article maybe 10 years ago about a Master of Fine Arts in programming.

And like, I don't know, I can't remember if this was like a real program or just kind of a speculation, but this idea like, when you go and become an artist, you spend a bunch of time—obviously you spend a bunch of time like making art, but also like looking at the work of like old masters and attempting to copy that by hand.

And of course you could take a photograph of a famous painting, that's going to give you like an exact reproduction, but that recreating it by hand, the things you do in like art and design programs where you like collectively talk through things, I think all of these skills, like we're going to have to figure out how to apply them to data science and programming today, like super duper important.

All right, wonderful. Well, we have literally one minute left, so I will say let's wrap up and everybody say thank you to Hadley for joining us. This was so much fun.

If you want to sign up for the waitlist for Posit AI stuff, Nick has put that in the chat actually, posit.co/products/ai. You can sign up for the waitlist for this private beta for the tool that Hadley is using.

And then of course, if you would like to go explore all of the AI tools in Positron, those are all open for you to explore. You can go check those out right now. Thank you so much for joining us. This was a lot of fun.

I hope that you will join us on March 10th with John Harman, who is going to help us learn how to submit TidyTuesday datasets. Don't forget that on March 3rd we are not meeting, but there is going to be a webinar with Satish from Johnson & Johnson, who's going to be talking about the sort of IT perspective of scaling Positron into Johnson & Johnson as a sort of all-in-one IDE where everybody can be happy using the tools they want to use. All right, Hadley, thank you so much.

Can I add just one quick extra plug for Posit AI right now? That is, it's currently a free beta because we're trying to understand like what's helpful for people. And so it is free.

So if you do want to learn a little bit of like AI-powered data analysis with like no money down, at least for a little while—like we can't do this forever because we are a business—but at least if you want to get your toes wet in AI-supported, empowered data science, like Posit AI is a great way to do that right now.

All right, fantastic. And I will see everybody on Thursday at the Data Science Hangout. I will also see you next week at R/Pharma, where I am going to be with Domi Pack doing a trivia thing. If you are attending R/Pharma, I'll see you there. Bye, everybody.

See you on Thursday and see you next week. Bye.
