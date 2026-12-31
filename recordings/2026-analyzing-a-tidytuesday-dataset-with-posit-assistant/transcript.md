# Analyzing a TidyTuesday dataset with Posit Assistant

**Hadley:** I am Hadley, and I'm chief scientist at Posit, and I make R packages.

**Libby Heeren:** Hadley makes R packages, no big deal. Hadley, what are you going to be doing with us today? Would you like to go ahead and share your screen?

**Hadley:** I am going to do a live analysis of this week's TidyTuesday data, which I suspect was influenced by this event. Slight suspicion.

**Libby Heeren:** Can everybody tell Hadley if his RStudio screen is big enough? Because it's pretty small to me. Help me out, y'all. Tanzy has zero ideas for cofftalk these days. Are you cofftalked out, Tan?

Yeah, a little bigger won't hurt. Let's go slightly larger and we'll be good.

**Hadley:** I did make it one bigger, so—

**Libby Heeren:** Yes, we're good.

**Hadley:** Cool. I'm going to be using, unusually for me, RStudio to do this because I'm going to be demoing/trying out Posit Assistant because this is something that a bunch of folks at Posit have been working on recently, and I want to kick the tires and see how it goes. But I think what I will show you, many of these ideas are going to apply regardless of what AI assistant you use, but we're going to give it a go and see how it goes.

You'll notice the way I'm going to start is I have this `AGENTS.md` file. This is a file that's going to be used by most coding agents. It's going to be loaded automatically. This is a good place to put things that you want to apply in your analyses.

I'm going to put one thing that I know is going to come up, which is use the nanoparquet package for reading Parquet files. I'll talk about what a Parquet file is in a little bit if you haven't heard of them. I also promised Gen Z, so please use Gen Z and emoji. We'll see how that goes.

I'm going to quickly jump over to the TidyTuesday. To get started, there's lots of automated ways to get this data, but I'm going to say, hey, Posit AI, can you please download the data from here and save it as Parquet and create a data dictionary and save it in `AGENTS.md`? Let's see how it does.

I'm going to give it permission. Posit AI has a pretty conservative permission model. It's not going to read anything from the web without your explicit permission. But it tried something that didn't work. It's going to try something else. Now it's got it.

Again, it's going to ask me if it's okay to run R code. That's why we're here today. I'm going to say, go for it.

You can see it's running a bunch of code. What's it doing? It read the tidyverse. It read that CSV file. It's going to take a quick look at it to make sure.

Then it's going to save it as a Parquet file. You can now see you've got NZ agriculture Parquet. Then it's going to create a data dictionary, again asking if it can edit this file. I'm going to say, go for it.

It's not doing a great job of giving me Gen Z. “The dataset is low-key interesting.” Okay. Agriculture production stats, New Zealand, 1985 to 2023 in farm areas. Okay.

You might wonder why I used a Parquet file. Do we have any way to do a quick show of hands, Libby?

**Libby Heeren:** Maybe not in Zoom. People should have reactions.

**Hadley:** Yeah, maybe a reaction?

Let's do a quick thumbs up or raise your hand if you've heard of Parquet files before or used them before.

**Libby Heeren:** I'm seeing lots of raised hands. Quite a few.

I will say I've never used one. I've heard of them obviously, but nope.

**Hadley:** I'd say I think Parquet files are superior to CSV files in just about every possible way, except for one, and that's you can't open it in a text editor and look. That's because it's a binary file format, which makes it much smaller and generally much faster.

The other big advantage over CSV files is that CSV files don't really have types of columns. You can figure out if it's a number or a string, but there's no real way to record that it's a date or a datetime or a factor. Parquet files have all of that.

What I do now whenever I'm doing a data analysis, the first thing I do is create a Parquet file because I know in every subsequent step of the analysis, I'm going to read that in. I know as a Parquet file, it's going to read in really quickly and it's going to have all of the correct column types. My factors are going to stay as factors, my dates are going to stay as dates, my datetimes are going to stay as datetimes.

Really recommend doing this. Also great if you're collaborating with anyone using any other language. Every language has tools for reading Parquet files. Python, you can easily stick them into a DuckDB database.

I've got my Parquet file. I have got a little data dictionary and again this `AGENTS.md` file. This is going to be given as additional context every single time I use the assistant.

If I start a new session, I can say, “What variables are in the NZ agricultural dataset?” It shouldn't have to do anything to answer this because it's going to look at that agents file, that memory file, and it can tell me what's going on.

We've got the data loaded into R. We've put it as a Parquet file. 32 kilobytes, so not dealing with a big dataset. It's got five variables, low-key, no cap.

What have we got? We've got the year ended June. Oh, forget this. This is one of the most irritating things about New Zealand. The fiscal year ends in June, which is famously confusing. We've got some agricultural categories. We've got the value, we've got the unit, and we've got the label.

One of the motivating things about this was, when I was growing up, for every human in New Zealand, there are approximately 22 sheep. Now that has radically dropped to about 4.5 sheep. Let's see if we can do a time series of that.

One of the suggestions from Posit AI is create a visualization of sheep populations. Let's click on that and see what happens.

It's going to run some code to look at various different types of sheep. We've got a lot of very sheep-specific terminology, which now I'm like, do people know what a hogget is? That's very sheep-specific. Anyway, I think a hogget is a sheep that is two years or older. A lamb is less than one. That's just fake. A wether is a male sheep that's been neutered. You're getting a lot of sheep terminology today.

**Libby Heeren:** From Derek in the chat real quick. Derek says, “I see you're using Claude Sonnet 4.5. When would you switch to Opus?” That's a good question. Not really doing anything heavy-duty, right?

**Hadley:** Yeah, that's a good question. Probably for stuff like this, even Haiku is fine. I'm not sure. I know for me when I'm programming, I'm just like Opus 4.5 all the time. For me, I don't really care about the cost, so I'd rather just spend whatever it takes.

But maybe if we see anything squirrely or looking a bit weird, we will try switching to Opus and see if that does any better.

We've got this plot now. Interestingly, I can say, well, add a line. This is one of these places where, yes, I do know how to do this in ggplot2, or at least I did at some point, but interestingly, I guess, how old was I when—

I see. We don't have any yearly data here. I'm asking, it's doing a bunch of calculations.

**Libby Heeren:** There's the tea. Oh my goodness.\
**Hadley:** Here's the Gen Z slang that was promised.

My entire life, the number of sheep in the sheep population in New Zealand has been dropping.

But it’s not just the absolute number of sheep that I think is interesting, it’s the ratio of sheep to people. Let’s see what we can do there.

I’m going to try and do what I would do when I’m not doing this live, which is I’m going to type and I’m not going to fix any of my typos because I assume that the LLM will figure it out. It might be confusing for you as a human, but hopefully the LLM will figure it out. Hopefully.

**Libby Heeren:** Let’s pause for two seconds for questions. Also, Nick says, “Do we have a Gen Z human in the loop to verify the syntax?” Logan says, “Can confirm.” Thanks for being our resident Gen Z, Logan.

Jared asks, “Is that just correlation or is Hadley responsible for depleting the New Zealand sheep population? Is this a causal relationship here?”

**Hadley:** Probably not, as far as I know.

**Libby Heeren:** Legitimate question. Rob asked, “How many bow ties does Hadley own?”

**Hadley:** Not that many. I don’t know, like six bow ties, but I stopped wearing them because I stopped wearing shirts with collars.

**Libby Heeren:** Oh, I thought you were going to say you stopped wearing shirts. I was like, questionable choice.

**Hadley:** Shirts with collars.

**Libby Heeren:** Rob says he owns over 50.

**Hadley:** Oh my goodness. This is interesting. The ratio is almost more interesting, but how did it figure out what the population of New Zealand was?

This is interesting. The code says, “Get New Zealand population data from a reliable source using World Bank, UN data or similar,” but for now it approximated it. It made up the New Zealand population numbers for some randomly picked sequence of years and then linearly interpolated them.

This is one of the reasons AI is super useful for helping you with your data analyses, but it can make some questionable decisions. Let’s say, “Let’s get some real New Zealand population data.”

**Libby Heeren:** While we are asking Sonnet to do that, Russ asked, “Can the Posit AI assistant use voice to text so people don’t have to type and you can dictate and the computer will convert it to text?”

**Hadley:** Not yet. You can use a general dictation tool. What the? Oh, okay, that’s fine. It’s like, “Okay, well, I’m going to try and look for New Zealand population data in the current directory.” It’s not going to find anything, so good luck with that.

Now I forgot. What was the question again? Oh, voice dictation. You can use something built into your computer or some other add-on package.

This is something we’re pretty interested in. Joe Cheng in particular has done some experiments. It is interesting how using voice changes the way you interact with data. You might have seen my ggplot demo that I did at Posit Conf last year. Definitely interested in doing more of that.

It seems it’s doing a bunch of work. Let’s check in. It looked to see if it could use the `wbstats` package. Then it called the World Bank API directly, which is pretty cool.

**Libby Heeren:** Whoa, whoa. Wow.\
**Hadley:** It clearly knew to do that, which is interesting.\
**Libby Heeren:** Then it got you the little JSON data and parsed it.

**Hadley:** It copied and pasted that into the code, though. Let’s do this more systematically. How about you write code to save the JSON file and then parse it when you create a Parquet file?

**Libby Heeren:** Isabella put the link to that talk in the chat, by the way, and if you’re watching this later, the link is in the description. Go check the resources.

**Hadley:** Most of what I’ve been doing here is ephemeral in this chat, but of course, as a data scientist, you want to end up with some reproducible artifacts. I’m telling it to create this New Zealand population file. I’m going to run it because I want to check what it’s doing. It really loves to put everything—

**Libby Heeren:** Anna did put the Wikimedia New Zealand data total population in the chat for us so we can go look at it. Let’s work our way through this. We have a few questions in a row here while you’re working through things. What’s the purpose of the `AGENTS.md` file and what goes in there?

**Hadley:** This is the memory for the agent. This is where you put anything that you want the agent to always know every time you start with a clean chat. I think there are two big things here: code style and, I would say, data dictionary.

**Libby Heeren:** It’s like a really involved system prompt?

**Hadley:** Yes, it’s exactly a system prompt. It’s added automatically. Obviously, Posit AI has a system prompt of its own. This gets combined automatically.

This is something that you should be building up as you work with a dataset. I think this is a good place to put your basic data dictionary. You might want to put that in the README, now I think about that. Is that something for humans to read as well?

But then you could say, “Always read README.” Because there’s a balance you want to strike between what information you’re giving specifically to the LLM and what information you want to share with your colleagues as well. Anything that you want to share with another human, you probably want to put that in the README.

I’m going to keep this stuff more for agents. When I notice a behavior that annoys me, I’m going to add something to this `AGENTS.md` to try and stop it from doing that thing. That’s why I said only use comments here.

**Libby Heeren:** We have another couple of questions that are along the same line. Daniel asked, “How does Posit AI in RStudio compare with the current Positron AI assistants?” I think that the answer is that it’s like an amalgamation of Databot and Positron systems.

**Hadley:** It’s complicated. They are going to align. They’re going to become the same thing eventually.

The big challenge is Posit AI is basically a consumer product. What that means is we are going to pick the LLM for you. We believe that Claude is the best right now, the best LLM for writing R code and doing data science. We’re going to pick that for you. We’re going to write all of our tooling to work specifically with Claude.

Positron Assistant works inside Positron, which has to get installed inside lots of enterprise customers. Enterprises, big companies, for obvious reasons, don’t want to be sending their data out to some random LLM on the internet. They want to be using their own internal LLM.

Companies have standardized on all sorts of different LLM providers. Sometimes the big ones like Claude and Anthropic, or they’re going through Azure or Databricks or Snowflake or something. Sometimes they’ll pick some total wackadoo thing and they’ve chosen to inflict that on their employees. Positron Assistant has to work with all of those.

In the long run, they’re going to come together and be one tool, but it’s taking a little while to figure out how to do all that.

**Libby Heeren:** Let’s get back to the code with our last question, which is, “Will all the code generated by Posit Assistant be stored in the session somehow to let somebody review what the agent generated?”

This is a great question that I get every time we talk about this. Where is all of this code that it’s creating in this side panel going? How do you keep track of it?

**Hadley:** It does not. This is purely ephemeral code. You should treat this in the same way as the code that you type interactively.

For example, what I’ve done here is explicitly asked it to save an R file. This is the file that I would then check in to Git. This is the thing that I can start with a clean session, run this, and now I’ve recreated that Parquet file again.

Nothing has changed in the sense of how you’re going to record what you’ve discovered in your analysis. You should still be creating R files and QMDs or R Markdown files. That’s still your responsibility. I think it still makes sense to be starting clean sessions again to ensure that you do have all that information tracked correctly.

**Libby Heeren:** Instead of you putting the code in an R file, it’s an agent putting it in the R file. For anybody who wasn’t here in the very beginning, it did ask Hadley’s permission to do that. It was like, “Hey, can I write R code?” And Hadley was like, “Yes, you can write R code.”

**Hadley:** Next set of questions.

Since I’ve restarted this session, it’s going to do this again. It’s going to ask me for permission again. I think currently it’s always asking you for permission and you’re like, “Go ahead and do it, I trust you.” That’s something we still need to, I think, do better at.

But again, everything I do in this, everything I learn, I want to record somewhere. Now my data dictionary has been updated. I’ve got this Parquet file. I’ve got the source, I’ve got the description, I’ve got the column types. I’ve got this key context, which I think is important. And then I’ve got this New Zealand population dataset.

Again, I think good practice, I’m always restarting my R session, restarting my chat session, and now I can say, create a plot that shows how the ratio of sheep to people was. You can see, because I said in the `AGENTS.md` there’s a data dictionary in the `README.md`, it knows to do that. I’m going to start by reading the README, always a good sign. Then it’s going to look for sheep data again. Let’s pick total sheep.

It’s done. It’s run a bunch of code and it’s created this plot. Again, this plot is ephemeral. You should think of this chat pane like you’re typing something in the console. If I want to keep this, I should say, make me a Quarto report about this. It’s going to give me a report. It offers the sections and I’m going to say go for it.

It’s going to slap. That’s good.

**Libby Heeren:** Are you open to a pause to ask more questions?

**Hadley:** Yeah, let's do it.

**Libby Heeren:** We have some questions that have come in, mostly about Posit Assistant. One is from David: Does Posit Assistant also support skills files?

**Hadley:** I can't remember off the top of my head. I think either it does or it will do in the near future because it is skills files. The idea with skills files is instead of dumping absolutely everything into one giant agents file, the skills work something like that: if you need to know how to do a linear regression, need linear regression by—

Then Posit AI will only read that if you need to do a linear regression. That's, in a nutshell, all skills is. It's like a reference to a Markdown file that will get read on demand.

**Libby Heeren:** Perfect. Megan asked, were we always able to add `AGENTS.md` in Positron too?

**Hadley:** Yes, always in the scheme of AI, that's like a month. Yes, this has always been true.

**Libby Heeren:** So much is changing so quickly in the world of AI assistants that always is maybe a few weeks ago when things started. Another one is from Becca: Did Hadley choose the name agents, like `AGENTS.md`, or does each session have an agents file similar to having a README?

**Hadley:** `AGENTS.md`—I'm blanking on the convention. This is a convention that lots of different AI agents will look in. Posit Assistant definitely will. I think if you use Claude Code in the terminal, it will also look there. If you use Codex or Gemini, a lot of these other ones are standardizing on this `AGENTS.md` file because for a while, a long, long time ago in AI times, it looked like you'd have a `CLAUDE.md`, a `GEMINI.md`, a `CODEX.md`, and then people decided that that was ridiculous and we should have one kind of MD.

But I do think this idea of telling it to read your README is a good principle because if the README is aimed for humans, most of that context you want the agent to have as well. I think one of the things that LLMs make us do more of that is good for us and we always should have been doing more is writing down more of these assumptions, being very clear, so when we're both working with our AI collaborators and our human collaborators, everyone knows what we're talking about, we're all on the same page.

**Libby Heeren:** Great. We have so many more questions, but let's go forward in our code a little bit and then we'll stop and do some more questions.

**Hadley:** Let's fix one thing that drives me bonkers about AI-generated code, which is—this is the type of thing you can put in your agents file, your pet peeves. Now I can say fix the thing. Then hopefully this will be like, yep, okay. It's going to propose a change and it's going to delete that. Thank you. It's also nice, it's always going to apologize for screwing up even if it didn't do anything wrong.

I've got this QMD. This is the thing that's going to persist over time. I don't love the fact that it's added all of this text, but I do like the fact that it's talked about the data sources. The data prep was pretty simple. It extracted the sheep data, aligned it with population data, which is interesting. It made this decision to add one, which is probably—maybe you should be taking the middle, do some kind of linear interpolation. I don't think that's going to change the message overall, so I'm not going to care about that.

**Libby Heeren:** Is any of the stuff that I put in this report in Gen Z speak, or is it only what it's returning to you in the chat?

**Hadley:** Oh, interesting. I don't think it is.

**Libby Heeren:** I'm curious.

I don't see any no caps. I don't see any fires.

**Hadley:** That's disappointing.

I think what happened, however, is you'll see that if we scroll up here—oh, it used a skill. It must support skills because there are some baked-in skills. One of those skills is the Quarto report skill. I suspect all of this skill probably says something about the language. Let's see if I can—

This is the skill used for creating reports. I bet—oh, that's a bug. It doesn't show the whole thing. It just does the dot dot dot anyway. I bet there's something in there, but we can override that by being more explicit.

**Libby Heeren:** While we are pausing for a ridiculous, unhinged reason, let's ask some more questions. Also, hey, Garrick. Garrick's in the chat. Garrick Aden-Buie. Let's hop over and check out what we've got. Noor had asked, can Posit Assistant create an `renv` as well? Would you use an R environment, `renv`, with Posit Assistant?

**Hadley:** That's a good question. I would imagine it could. I'm going to tell it to use Gen Z dplyr too, so we've got a fully Gen Z-compliant report. I don't know. We'll let it finish creating this report, but I bet if you use—

**Libby Heeren:** Oh my goodness.\
**Hadley:** I'm going to redo the report. Oh, it didn't. I need something.\
**Libby Heeren:** You need to install—\
**Hadley:** Gen Z dplyr is not part of my day-to-day workload and is—

**Libby Heeren:** It's not?

**Hadley:** It's not part of the tidyverse.

**Libby Heeren:** Isabella's cat entered the chat.

Oh my gosh.\
**Hadley:** Oh no, it's failed. AI has failed.

**Libby Heeren:** Oh, it's okay. It's still in beta.

**Hadley:** This is a good reason as to why using Git with these AI assistants is so important, because I've got no way to roll back to a version that worked. It's going to have a go at converting it back, but it's not like rolling it back in time. It's translated dplyr to Gen Z dplyr and now it's translating Gen Z dplyr back to dplyr. You can imagine how errors are going to potentially propagate.

**Libby Heeren:** Propagate, yeah, for sure. Brent had asked, is Claude also the best for Python code? What a good question. I think Isabella tried to answer this one in the chat, but I would love to hear from everybody what they think is the best for each of the languages that they use. Hadley, do you have any—

**Hadley:** I don't know if it's best, but I have strong opinions about R code. I do not have strong opinions about Python code. I'm sure it's good enough. I'm sure it's really good. I'm sure it's fine.

**Libby Heeren:** I find it's fine. I find both Claude and GPT are pretty good at writing Python code. I find that Claude is probably better at writing R code than GPT, though.

Tony had asked, if you add a behavior or a requirement to `AGENTS.md`, does it take on the fly as you continue prompting or do you need to restart or refresh something at some point in order for it to reabsorb the stuff that you've added to `AGENTS.md`? I love this question because I have the same one.

**Hadley:** We saw an example of that because remember I changed the agents file to say do not use this and then in the same chat session I said fix the theme. And you can see, I literally saw the memory file—I'm gaslighting Posit AI here, right? Because at the time it wrote this code, it didn't know I didn't want it to use `theme_minimal()`.

But because the agents file gets reinjected at the very top of the chat history as part of the system prompt every single time, it feels bad for messing up. You do not need to restart the chat. But obviously it's only this agents file—it isn't going to reread the README every time, so you'd probably have to ask it to do that, or it might figure that out if there's a dataset.

**Libby Heeren:** Okay, great.

We have one more question from Anna, but I think that it will move us forward in our code because she had asked, what if you asked the agent why something happened? Why did that ratio fall off? Because she was saying, my guess is that, would it look on the internet? Would it go try to Google why did the ratio fall off?

**Hadley:** I'm going to give you my prediction, and then we'll see what it does. I think it's going to guess. It's going to use its background knowledge—it's going to hallucinate an answer. We're not going to know which is which, but let's ask it.\
**Libby Heeren:** But it's not going to write Bayesian code to do a whole causal analysis for us, probably.\
**Hadley:** And we don't have the data for that, so let's see.

It's a good place to start. Is it because the sheep population decreased or the human population increased?\
**Libby Heeren:** It's sticking to the data, we think, at this point.

**Hadley:** It's sticking to the data here. It's digging into the data, and then it says, “Look at key years.” It picked 1982, 1985, 2000, and 2025. I've got no idea why it picked those years. Not evenly spaced. Very not evenly spaced. And then it tells me that the 1980s were a turning point.

It's doing some peak. Now it's giving me some speculation. Economic reforms. Now this is like, is my New Zealand historical knowledge of sheep agriculture up to this? I think that's correct. I know that New Zealand agriculture used to be heavily subsidized by the government, and then they dropped those subsidies in favor of more free-market economics. I have no information about the global wool market.

This is a question. Dairy conversion and land use changes. This seems a little implausible to me because sheep are fine on steep hills. Most of the sheep country in New Zealand are pretty steep hills, and you can't put cows on steep hills. I'm skeptical about this, but again, no expert.

But I could say, let's see if we've got some data here. Look at the dairy cattle numbers to see if they rose as sheep fell.

**Libby Heeren:** I think it's important to point out as we're going through this that if you did not know how to code in R, you would not be able to filter through and quickly look back at the code that Posit Assistant is writing and tell whether or not it's BS. Whenever somebody asks me, “Do I still need to know how to code?” I always say yes, because even if you are using an LLM, you have to be like you're training an intern right now. You're training a wildly talented intern who is super unhinged and chaotic, and you still have to look at everything that they do.

I figured I would ask your opinion on that, Hadley. Do you still need to know how to code in 2027?

**Hadley:** Just on the unhinged intern, yes, this is an unhinged intern, that thing. This is not literally the smoking gun. This is showing that there are lots more. Does using caps lock increase the likelihood that the LLM is going to listen to your `AGENTS.md` file? No, there's a lot of mythology around this.

People have said, “If you use a double Y axis, I will fine you $200.” There's all this mythology around—

**Libby Heeren:** Oh my gosh, do LLMs have loss aversion?

Good luck trying to use a double axis in ggplot anyway.\
**Hadley:** It's built to stop you.

**Libby Heeren:** I know. It's built to stop you, and it still did it. Anika was saying, “I'm enjoying Hadley's sheep knowledge.” Me too.

**Hadley:** Who knew? Who knew I had so much sheep knowledge?\
**Libby Heeren:** I have secret cattle knowledge too because my family owns a cattle ranch.\
**Hadley:** See, there's another. Doesn't want to be fined $200.

People have done it. You can also do the opposite.\
**Libby Heeren:** Like David says, “Caps lock does not make a difference to the AI, but it sure feels better to use them sometimes.”

Yep.

**Hadley:** I'm not convinced it doesn't make a difference because it is like this shouting, and LLMs are trained on human knowledge.

**Libby Heeren:** Oh, we're going to fine Russ at least $200 for his sheep pun.

**Hadley:** I can't remember. I'm blanking on his name. He's Max, and he has an AI blog.

**Libby Heeren:** Oh my gosh, Isabella just pointed out that the subtext on the graph says, “Sheep really said it's giving dairy and dipped.” Oh my goodness.

You got Gen Z in your chart.

**Hadley:** I put an emoji in the chart label.\
**Libby Heeren:** I love it. Skull emoji.\
**Hadley:** The fact that the emoji works like that—Thomas Pedersen spent literally a year of his life on the entire font stack to make that possible.

**Libby Heeren:** Really? Thank you, Thomas Pedersen. You're the best.

**Hadley:** But also, now that we've got rid of the double Y axis, that imaginary crossing point no longer exists. You can see, yes, there was a rise in the number of dairy cattle, but nowhere near enough for that to be explanatory.

In the context of millions of animals.

**Libby Heeren:** I wanted to do a quick shout-out because John in the chat had given a shout-out to Jenny Richmond, who submitted this dataset. If you do not know John Harmon, John Harmon is the one who is doing all the stuff behind the scenes, making the TidyTuesday repo work and what it is. He does a massive amount of work. Huge round of applause in the chat and the internet in general for John and all the work that he does.

Jenny Richmond has submitted so many datasets to TidyTuesday. She might have the record number of times I've seen the same name come up as a curator. Thank you so much to Jenny. Also, Jenny's a delight. If you get to talk to her and meet her, do that because she's amazing and fun. She is also in New Zealand, so super close-to-home data for her.

I also wanted to let you guys know that we're going to have John Harmon here with us at the Data Science Lab. He is going to be here on March 10th talking about how to submit a TidyTuesday dataset. He put together some curation functions for TidyTuesday so it's so much easier to submit now. We're all going to get together and submit datasets after that, y'all, right?

Back to you, Hadley. I had a question in the chat from Russ that was like, could Hadley have done this faster without an LLM? What do you think?

**Hadley:** This is the blog. I'll Slack that to you as well so you can share it. But this is an interesting experiment with all these ways of offering a tip. I think there's a bunch of threads further down, like threatening to kill it, give it COVID-19, make it gain weight, fire it. It turns out these mostly don't do anything, but it's a fun analysis.

**Libby Heeren:** I love it. Oh, and also John wanted to point out there are people who have submitted way more. Tom Mock started TidyTuesday. John does a billion of them. And then also Tracy Teal. We have internal contributors and outside contributors. We're so thankful for all the work that all of you do.

**Hadley:** In this case, could I have done this faster with an LLM? Probably. I wanted to show you one case. I did another TidyTuesday—

**Libby Heeren:** Your screen dimmed a little bit. Oh wait, it's come back. There we go.

**Hadley:** Oh, that's weird. I looked at the previous TidyTuesday, which is the astronomy picture of the day. One of the things I did with it is a clustering, a text clustering on the image descriptions. I could have figured this out eventually, but getting something that quickly gave me the results without me having to remember all the details of how do I use tidytext to do text clustering, that was super appealing.

I want to show, it chooses the number of clusters.

**Libby Heeren:** As a reminder, this is last week's analysis, right?

**Hadley:** Oh, this is a couple of weeks ago now. But when you do cluster analysis, you have to choose the number of clusters. There's a bunch of heuristics. But I think whenever you do cluster analysis, you want to do a little bit of experimenting. Like, are my results robust to different numbers of clusters? What I did, I was like, make me a Shiny app that lets me explore that.

**Libby Heeren:** This is one of my favorite uses for Shiny apps, y'all. I make apps all the time that let me step through something and look at it. Like one time I was doing a little project where I was classifying Bluesky posts.

I was like, I'm going to pre-classify these with an LLM, and then I want to build a Shiny app and have the Shiny app feed me each one and tell me what it had assigned it, and then I can decide whether or not it was something. I was trying to classify replies versus posts. Just basic stuff to see if I could do it.

It was amazing.\
**Hadley:** The ability to write a Shiny app like this in two or three minutes, this is really cool. Like, yes, I could have written this Shiny app. I probably never would have before because it would have felt like the cost-benefit tradeoff wasn't there.

But now, just give it a go, and with an LLM, it's not a super complicated Shiny app, and that's fine.\
**Libby Heeren:** It's a throwaway, so it doesn't have to be pretty. James Wade's talk at Posit Conf last year was about this: throwaway Shiny apps, why you should build them and throw them away.

**Hadley:** Because the cost of writing a bunch of R code is now much cheaper than it ever was before. Yeah, do it.

That reminds me of the question asked earlier that I don't think I answered, which is: does it still make sense to learn how to code in 2026?

**Libby Heeren:** Yeah, Ben had asked that again in the chat. I want to hear Hadley's answer to that.

**Hadley:** I want to say, yes, I think understanding code is still really important. I do think the tradeoff between the ability to read code and ability to write code has changed because now we can generate so much code quickly with an LLM. Your ability to read that code quickly, figure out, understand what it's doing and if it's the right thing, and then either make small tweaks by hand or tell the LLM to fix it. But if you don't know what it's doing, that just seems like such a dangerous place to be in.

To do a good cluster analysis, you still need to understand, oh, the number of clusters is really important. There's no magic way to figure out the correct number of clusters. You have to know the LLM will just give you some decent answer. You need to go and interrogate that further.

Still that subject matter knowledge, that ability to read code, that ability to go in—let's see if I can quickly switch back. You still want to create these datasets, and the ability to go in there and modify them directly is super important because being able to type a one instead of a two there, that's much lower effort than saying to the LLM, hey, can you please go to this specific plot and make this change for me?

One of the advantages of code is that it's precise language. LLMs are great at going from your vague human language to this precise code language. But if you already have that precision in mind, trying to tell an LLM what to do in human language to make a precise change, that's inefficient.

I think code is still important, but your ability to write code, I think, is less important than it used to be. Your ability to read code is still more important, and your ability to ask good questions, even more important.

**Libby Heeren:** I will say we have two minutes left, and I would love to end with one more philosophical question from Ben because I've been thinking about this a lot, which is: if one of the best ways to learn how to read code is to write code, what's going to happen if we're writing it less?

**Hadley:** Yeah, I don't know. We're going to have to learn new ways, make new tools, new ways of doing this. I think one of the things that's always intrigued me, I read this article maybe 10 years ago about a Master of Fine Arts in programming.

I don't know, I can't remember if this was a real program or just speculation, but this idea: when you go and become an artist, you spend a bunch of time—obviously you spend a bunch of time making art, but also looking at the work of old masters and attempting to copy that by hand.

And of course you could take a photograph of a famous painting, that's going to give you an exact reproduction, but that recreating it by hand, the things you do in art and design programs where you collectively talk through things, I think all of these skills, we're going to have to figure out how to apply them to data science and programming today, super duper important.

**Libby Heeren:** All right, wonderful. We have literally one minute left, so I will say let's wrap up and everybody say thank you to Hadley for joining us. This was so much fun.

If you want to sign up for the waitlist for Posit AI stuff, Nick has put that in the chat, posit.co/products/ai. You can sign up for the waitlist for this private beta for the tool that Hadley is using.

And then of course, if you would like to go explore all of the AI tools in Positron, those are all open for you to explore. You can go check those out right now. Thank you so much for joining us. This was a lot of fun.

I hope that you will join us on March 10th with John Harman, who is going to help us learn how to submit TidyTuesday datasets. Don't forget that on March 3rd we are not meeting, but there is going to be a webinar with Satish from Johnson & Johnson, who's going to be talking about the IT perspective of scaling Positron into Johnson & Johnson as an all-in-one IDE where everybody can be happy using the tools they want to use. All right, Hadley, thank you so much.

**Hadley:** Can I add one quick extra plug for Posit AI right now? That is, it's currently a free beta because we're trying to understand what's helpful for people. And so it is free.

If you do want to learn a little bit of AI-powered data analysis with no money down, at least for a little while—we can't do this forever because we are a business—but at least if you want to get your toes wet in AI-supported, empowered data science, Posit AI is a great way to do that right now.

**Libby Heeren:** All right, fantastic. I will see everybody on Thursday at the Data Science Hangout. I will also see you next week at R/Pharma, where I am going to be with Domi Pack doing a trivia thing. If you are attending R/Pharma, I'll see you there. Bye, everybody.

See you on Thursday and see you next week. Bye.
