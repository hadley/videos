# Analyzing a TidyTuesday dataset with Posit Assistant

**Hadley:** I am Hadley, and I'm chief scientist at Posit, and I make R packages.

![Hadley appears on camera, seated in front of bookshelves.](images/00017.jpg)

Hadley Wickham introduces himself.

**Libby Heeren:** Hadley makes R packages, no big deal. Hadley, what are you going to be doing with us today? Would you like to go ahead and share your screen?

**Hadley:** I am going to do a live analysis of this week's TidyTuesday data, which I suspect was influenced by this event. Slight suspicion.

![The project has an empty AGENTS.md file open, an empty environment, and the Posit Assistant panel on the left.](images/00032.jpg)

RStudio is ready for the live analysis.

**Libby Heeren:** Can everybody tell Hadley if his RStudio screen is big enough? Because it's pretty small to me. Help me out, y'all. Tanzy has zero ideas for cofftalk these days. Are you cofftalked out, Tan?

Yeah, a little bigger won't hurt. Let's go slightly larger and we'll be good.

**Hadley:** I did make it one bigger, so—

**Libby Heeren:** Yes, we're good.

**Hadley:** Cool. I'm going to be using, unusually for me, RStudio to do this because I'm going to be demoing/trying out Posit Assistant because this is something that a bunch of folks at Posit have been working on recently, and I want to kick the tires and see how it goes. But I think what I will show you, many of these ideas are going to apply regardless of what AI assistant you use, but we're going to give it a go and see how it goes.

You'll notice the way I'm going to start is I have this `AGENTS.md` file. This is a file that's going to be used by most coding agents. It's going to be loaded automatically. This is a good place to put things that you want to apply in your analyses.

I'm going to put one thing that I know is going to come up, which is use the nanoparquet package for reading Parquet files. I'll talk about what a Parquet file is in a little bit if you haven't heard of them. I also promised Gen Z, so please use Gen Z and emoji. We'll see how that goes.

![The file contains one bullet directing the agent to use the nanoparquet package for Parquet files.](images/00149.jpg)

Adding a Parquet instruction to AGENTS.md.

I'm going to quickly jump over to the TidyTuesday. To get started, there's lots of automated ways to get this data, but I'm going to say, hey, Posit AI, can you please download the data from here and save it as Parquet and create a data dictionary and save it in `AGENTS.md`? Let's see how it does.

![The submitted prompt requests a download, a Parquet file, and a data dictionary in AGENTS.md. The open file also asks for a Gen Z accent and emoji; no assistant result is visible yet.](images/00193.jpg)

Asking Posit Assistant to prepare the TidyTuesday data.

I'm going to give it permission. Posit AI has a pretty conservative permission model. It's not going to read anything from the web without your explicit permission. But it tried something that didn't work. It's going to try something else. Now it's got it.

![The first GitHub fetch returns page navigation rather than the desired content. The assistant says it will try the raw URL directly.](images/00205.jpg)

Posit Assistant retries the data source.

Again, it's going to ask me if it's okay to run R code. That's why we're here today. I'm going to say, go for it.

![A permission prompt offers options to allow the code for the session, allow it once, or decline. The code will download the agriculture data and save it using nanoparquet.](images/00217.jpg)

Posit Assistant requests permission to run R code.

You can see it's running a bunch of code. What's it doing? It read the tidyverse. It read that CSV file. It's going to take a quick look at it to make sure.

![The assistant loads tidyverse and nanoparquet, reads the CSV, and runs glimpse. The result has 4,739 rows and five columns.](images/00229.jpg)

The downloaded data is inspected in R.

Then it's going to save it as a Parquet file. You can now see you've got NZ agriculture Parquet. Then it's going to create a data dictionary, again asking if it can edit this file. I'm going to say, go for it.

![The file nz_agriculture.parquet appears in the file pane. A permission prompt asks to edit AGENTS.md to add the data dictionary.](images/00241.jpg)

The Parquet file is saved, and an edit is proposed.

![The console confirms that nz_agriculture.parquet was saved, and the file appears in the Files pane. Posit Assistant shows a proposed data dictionary for AGENTS.md.](images/00254.jpg)

Saving the agriculture data as Parquet

It's not doing a great job of giving me Gen Z. “The dataset is low-key interesting.” Okay. Agriculture production stats, New Zealand, 1985 to 2023 in farm areas. Okay.

![AGENTS.md describes the New Zealand agriculture dataset and begins a column dictionary. The assistant’s response calls the dataset “lowkey interesting,” following an instruction to use a Gen Z accent.](images/00266.jpg)

The generated data dictionary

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

![The assistant runs glimpse(dataset) and reports 4,739 rows and five variables: year_ended_june, measure, value, value_unit and value_label, with a brief explanation of each.](images/00425.jpg)

The assistant describes the dataset variables.

We've got the data loaded into R. We've put it as a Parquet file. 32 kilobytes, so not dealing with a big dataset. It's got five variables, low-key, no cap.

What have we got? We've got the year ended June. Oh, forget this. This is one of the most irritating things about New Zealand. The fiscal year ends in June, which is famously confusing. We've got some agricultural categories. We've got the value, we've got the unit, and we've got the label.

![The assistant’s variable list is visible, with “fiscal year ending in June” highlighted in the description of year_ended_june. The remaining entries describe the agricultural measure, numeric value, unit and descriptive unit label.](images/00534.jpg)

Reviewing the agricultural dataset’s columns.

One of the motivating things about this was, when I was growing up, for every human in New Zealand, there are approximately 22 sheep. Now that has radically dropped to about 4.5 sheep. Let's see if we can do a time series of that.

One of the suggestions from Posit AI is create a visualization of sheep populations. Let's click on that and see what happens.

![In RStudio, Posit Assistant suggests creating a visualization of sheep populations over time, and that request appears in the chat. The dataset has 4,739 observations and five variables.](images/00582.jpg)

Requesting a sheep population visualization.

It's going to run some code to look at various different types of sheep. We've got a lot of very sheep-specific terminology, which now I'm like, do people know what a hogget is? That's very sheep-specific. Anyway, I think a hogget is a sheep that is two years or older. A lamb is less than one. That's just fake. A wether is a male sheep that's been neutered. You're getting a lot of sheep terminology today.

![The ggplot2 code filters for “Total Sheep.” The resulting line rises from about 30 million in 1935 to roughly 70 million in the early 1980s, then falls to about 24 million.](images/00594.jpg)

The assistant plots New Zealand’s total sheep population.

**Libby Heeren:** From Derek in the chat real quick. Derek says, “I see you're using Claude Sonnet 4.5. When would you switch to Opus?” That's a good question. Not really doing anything heavy-duty, right?

![The assistant lists 13 sheep-related measures, including hoggets, lambs and total sheep. The model selector at the bottom shows Claude Sonnet 4.5.](images/00625.jpg)

Sheep categories and the generated plot remain visible.

**Hadley:** Yeah, that's a good question. Probably for stuff like this, even Haiku is fine. I'm not sure. I know for me when I'm programming, I'm just like Opus 4.5 all the time. For me, I don't really care about the cost, so I'd rather just spend whatever it takes.

![Posit Assistant is set to Claude Sonnet 4.5. The plot shows New Zealand’s sheep population rising to about 70 million in the early 1980s, then falling to under 30 million.](images/00638.jpg)

Sheep population plot in RStudio

But maybe if we see anything squirrely or looking a bit weird, we will try switching to Opus and see if that does any better.

We've got this plot now. Interestingly, I can say, well, add a line. This is one of these places where, yes, I do know how to do this in ggplot2, or at least I did at some point, but interestingly, I guess, how old was I when—

![Beside the plot, the assistant highlights the rise to a peak of 70 million and the subsequent decline. It suggests calculating the sheep-to-person ratio using New Zealand population data.](images/00683.jpg)

Posit Assistant summarizes the sheep population trend.

![A red dashed line marks October 14, 1979, just before the population peak. The assistant says the speaker was born shortly before peak sheep numbers.](images/00707.jpg)

Birth date added to the sheep population chart

I see. We don't have any yearly data here. I'm asking, it's doing a bunch of calculations.

![The assistant’s calculation reports that the speaker was two years old at the June 1982 peak. A table identifies 1987 as the first year more than five million below the peak.](images/00737.jpg)

Calculating age at the sheep population peak

**Libby Heeren:** There's the tea. Oh my goodness.\
**Hadley:** Here's the Gen Z slang that was promised.

![The response begins “Okay so here’s the tea” and uses slang to explain that the population peaked at 70.3 million in 1982 and had dropped by more than five million by 1987.](images/00749.jpg)

Assistant summarizes the sheep population decline

My entire life, the number of sheep in the sheep population in New Zealand has been dropping.

But it’s not just the absolute number of sheep that I think is interesting, it’s the ratio of sheep to people. Let’s see what we can do there.

I’m going to try and do what I would do when I’m not doing this live, which is I’m going to type and I’m not going to fix any of my typos because I assume that the LLM will figure it out. It might be confusing for you as a human, but hopefully the LLM will figure it out. Hopefully.

![In Posit Assistant, the typed request contains the typo “eratio.” The existing plot shows New Zealand’s sheep population peaking around 1982 and declining thereafter, with a dashed line marking Hadley’s birth in 1979.](images/00799.jpg)

Requesting a sheep-to-human ratio over time.

**Libby Heeren:** Let’s pause for two seconds for questions. Also, Nick says, “Do we have a Gen Z human in the loop to verify the syntax?” Logan says, “Can confirm.” Thanks for being our resident Gen Z, Logan.

![The assistant uses approximate historical population figures and interpolates between them. The displayed result lists annual estimates for 1935–1940, while the sheep population plot remains visible.](images/00811.jpg)

Estimating annual human population figures.

Jared asks, “Is that just correlation or is Hadley responsible for depleting the New Zealand sheep population? Is this a causal relationship here?”

![The ratio fluctuates around 18–22 sheep per person before falling steeply after the early 1980s to under five by 2025. A dashed line marks Hadley’s 1979 birth; the console reports a ratio of 20.1 that year.](images/00823.jpg)

Sheep-to-human ratio in New Zealand.

**Hadley:** Probably not, as far as I know.

![The assistant states that there were 20.1 sheep per person in 1979 and that the ratio peaked at about 22 to 1 in 1967 and again in 1981–1983. The adjacent plot shows the subsequent decline.](images/00828.jpg)

The assistant summarizes the 1979 ratio.

**Libby Heeren:** Legitimate question. Rob asked, “How many bow ties does Hadley own?”

![The plot shows the ratio around 20 sheep per person in 1979, then declining to about 4.5 by 2025. A dashed line marks October 14, 1979; the console reports a ratio of 20.1 for that year.](images/00835.jpg)

New Zealand sheep-to-human ratio in RStudio.

**Hadley:** Not that many. I don’t know, like six bow ties, but I stopped wearing them because I stopped wearing shirts with collars.

**Libby Heeren:** Oh, I thought you were going to say you stopped wearing shirts. I was like, questionable choice.

**Hadley:** Shirts with collars.

**Libby Heeren:** Rob says he owns over 50.

**Hadley:** Oh my goodness. This is interesting. The ratio is almost more interesting, but how did it figure out what the population of New Zealand was?

![The assistant’s code joins population data to sheep counts and divides the sheep count by population. A table lists the five years with the highest ratios, alongside the ratio plot.](images/00865.jpg)

Inspecting the sheep-to-human calculation.

This is interesting. The code says, “Get New Zealand population data from a reliable source using World Bank, UN data or similar,” but for now it approximated it. It made up the New Zealand population numbers for some randomly picked sequence of years and then linearly interpolated them.

![The assistant’s code defines approximate population figures for selected years and describes interpolating annual estimates. The result table begins with values for 1935 through 1940.](images/00877.jpg)

Assistant-generated population estimates.

This is one of the reasons AI is super useful for helping you with your data analyses, but it can make some questionable decisions. Let’s say, “Let’s get some real New Zealand population data.”

![The code fills in missing years and uses interpolation to estimate population. The resulting annual values appear beside the sheep-to-human ratio plot, which depends on that population series.](images/00906.jpg)

Interpolating the population series.

**Libby Heeren:** While we are asking Sonnet to do that, Russ asked, “Can the Posit AI assistant use voice to text so people don’t have to type and you can dictate and the computer will convert it to text?”

![In RStudio, Posit Assistant is processing a request for real population data. Its earlier response claims there were 20.1 sheep per person in 1979; the adjacent plot shows the ratio falling to under five by 2025.](images/00923.jpg)

Requesting real New Zealand population data

**Hadley:** Not yet. You can use a general dictation tool. What the? Oh, okay, that’s fine. It’s like, “Okay, well, I’m going to try and look for New Zealand population data in the current directory.” It’s not going to find anything, so good luck with that.

![The assistant says it will search for a reliable population data source and asks permission to run a bash command, offering options to allow or decline.](images/00935.jpg)

Posit Assistant requests shell access

![The assistant’s completed shell command shows one result: ./nz_agriculture.parquet. The population data request remains visible above it.](images/00947.jpg)

The local search returns an agriculture file

Now I forgot. What was the question again? Oh, voice dictation. You can use something built into your computer or some other add-on package.

This is something we’re pretty interested in. Joe Cheng in particular has done some experiments. It is interesting how using voice changes the way you interact with data. You might have seen my ggplot demo that I did at Posit Conf last year. Definitely interested in doing more of that.

![The console lists recent population figures. The existing plot shows the ratio falling from around 20 sheep per person to fewer than five, with a dashed line marking October 1979.](images/00971.jpg)

RStudio displays New Zealand population data and a sheep-to-human ratio plot.

![A table shows ratios from 21.4 to 22.4, led by 1981 at 22.4 sheep per person. The earlier ratio plot remains alongside it.](images/00983.jpg)

The console lists the highest sheep-to-human ratios.

It seems it’s doing a bunch of work. Let’s check in. It looked to see if it could use the `wbstats` package. Then it called the World Bank API directly, which is pretty cool.

![The assistant reports that wbstats is not installed, then uses a World Bank API request. A revised plot shows the ratio falling to under five by 2024; the console gives 20.5 for 1979.](images/00995.jpg)

Posit Assistant retrieves World Bank population data.

![The visible JSON identifies New Zealand and the indicator “Population, total.” The revised ratio plot and 1979 result remain visible.](images/01007.jpg)

The World Bank API response appears in Posit Assistant.

**Libby Heeren:** Whoa, whoa. Wow.\
**Hadley:** It clearly knew to do that, which is interesting.\
**Libby Heeren:** Then it got you the little JSON data and parsed it.

![The assistant reports that wbstats is not installed, then displays a World Bank API request and JSON response. The console shows a 1979 estimate of 20.5 sheep per person.](images/01022.jpg)

Fetching World Bank population data

**Hadley:** It copied and pasted that into the code, though. Let’s do this more systematically. How about you write code to save the JSON file and then parse it when you create a Parquet file?

![The assistant’s code parses JSON data and displays a table of years and population values, including 5,287,500 for 2024.](images/01034.jpg)

Parsing the population JSON in RStudio.

**Libby Heeren:** Isabella put the link to that talk in the chat, by the way, and if you’re watching this later, the link is in the description. Go check the resources.

![The chat prompt asks the assistant to save and parse the JSON, create a Parquet file, and put the code in nz_population.R.](images/01056.jpg)

Requesting a reproducible population script.

**Hadley:** Most of what I’ve been doing here is ephemeral in this chat, but of course, as a data scientist, you want to end up with some reproducible artifacts. I’m telling it to create this New Zealand population file. I’m going to run it because I want to check what it’s doing. It really loves to put everything—

![A completed write action appears beneath the request for a script that saves the JSON and creates a Parquet file.](images/01069.jpg)

The assistant writes nz_population.R.

![The open R script downloads and parses JSON, extracts the second element, converts year and population to numbers, and sorts by year. The assistant says the script also writes a Parquet file.](images/01081.jpg)

Reviewing the generated population script.

![In RStudio, Posit Assistant reports creating nz_population.R to fetch World Bank data and save it as JSON and Parquet. The editor shows the download and JSON parsing steps.](images/01093.jpg)

Creating a reproducible population script

**Libby Heeren:** Anna did put the Wikimedia New Zealand data total population in the chat for us so we can go look at it. Let’s work our way through this. We have a few questions in a row here while you’re working through things. What’s the purpose of the `AGENTS.md` file and what goes in there?

![The assistant says it created nz_population.R to fetch, save and parse World Bank JSON and write a Parquet file. The visible code downloads nz_population.json and parses it with fromJSON.](images/01107.jpg)

A reproducible population data script

![The script extracts the World Bank data, converts year and population to numeric values, and sorts by year. The environment lists the resulting population table with 65 observations and two variables.](images/01119.jpg)

Inspecting the population data

**Hadley:** This is the memory for the agent. This is where you put anything that you want the agent to always know every time you start with a clean chat. I think there are two big things here: code style and, I would say, data dictionary.

![The file contains agent instructions about the Parquet package, response style, and code comments, followed by a description and source for the New Zealand agriculture dataset.](images/01131.jpg)

Opening AGENTS.md

![A new Code style heading groups the package, tone, and commenting instructions above the New Zealand agriculture dataset section.](images/01143.jpg)

Organizing agent instructions

**Libby Heeren:** It’s like a really involved system prompt?

![The AGENTS.md file contains a description of New Zealand agricultural production data and the start of a data dictionary.](images/01152.jpg)

Agent memory open in RStudio.

**Hadley:** Yes, it’s exactly a system prompt. It’s added automatically. Obviously, Posit AI has a system prompt of its own. This gets combined automatically.

![The table lists column names, types and descriptions, including year, agricultural measure, value and units.](images/01155.jpg)

Data dictionary in AGENTS.md.

This is something that you should be building up as you work with a dataset. I think this is a good place to put your basic data dictionary. You might want to put that in the README, now I think about that. Is that something for humans to read as well?

![The visible text includes dictionary entries, context about the sheep-to-people ratio, and R code to read the agricultural parquet file.](images/01193.jpg)

Dataset documentation in a README tab.

But then you could say, “Always read README.” Because there’s a balance you want to strike between what information you’re giving specifically to the LLM and what information you want to share with your colleagues as well. Anything that you want to share with another human, you probably want to put that in the README.

![The file lists preferences for the parquet package, response style and code comments. A fourth bullet is being typed; README.md is also visible in the project files.](images/01205.jpg)

Agent-specific instructions in AGENTS.md.

I’m going to keep this stuff more for agents. When I notice a behavior that annoys me, I’m going to add something to this `AGENTS.md` to try and stop it from doing that thing. That’s why I said only use comments here.

![The file asks the assistant to use nanoparquet, adopt a Gen Z accent and emoji, comment only on non-obvious things, and read README.md for the data dictionary.](images/01252.jpg)

Agent-specific instructions in AGENTS.md

**Libby Heeren:** We have another couple of questions that are along the same line. Daniel asked, “How does Posit AI in RStudio compare with the current Positron AI assistants?” I think that the answer is that it’s like an amalgamation of Databot and Positron systems.

**Hadley:** It’s complicated. They are going to align. They’re going to become the same thing eventually.

The big challenge is Posit AI is basically a consumer product. What that means is we are going to pick the LLM for you. We believe that Claude is the best right now, the best LLM for writing R code and doing data science. We’re going to pick that for you. We’re going to write all of our tooling to work specifically with Claude.

Positron Assistant works inside Positron, which has to get installed inside lots of enterprise customers. Enterprises, big companies, for obvious reasons, don’t want to be sending their data out to some random LLM on the internet. They want to be using their own internal LLM.

Companies have standardized on all sorts of different LLM providers. Sometimes the big ones like Claude and Anthropic, or they’re going through Azure or Databricks or Snowflake or something. Sometimes they’ll pick some total wackadoo thing and they’ve chosen to inflict that on their employees. Positron Assistant has to work with all of those.

In the long run, they’re going to come together and be one tool, but it’s taking a little while to figure out how to do all that.

**Libby Heeren:** Let’s get back to the code with our last question, which is, “Will all the code generated by Posit Assistant be stored in the session somehow to let somebody review what the agent generated?”

![The assistant panel reports creating nz_population.R. The open script processes population data and writes nz_population.parquet, which appears alongside the script in the Files pane.](images/01363.jpg)

Assistant-generated R script in RStudio

This is a great question that I get every time we talk about this. Where is all of this code that it’s creating in this side panel going? How do you keep track of it?

**Hadley:** It does not. This is purely ephemeral code. You should treat this in the same way as the code that you type interactively.

For example, what I’ve done here is explicitly asked it to save an R file. This is the file that I would then check in to Git. This is the thing that I can start with a clean session, run this, and now I’ve recreated that Parquet file again.

![The console shows an R session restart followed by a command to source nz_population.R. The script's header says it fetches World Bank population data and creates a Parquet file.](images/01403.jpg)

Restarting the session to run the saved script

Nothing has changed in the sense of how you’re going to record what you’ve discovered in your analysis. You should still be creating R files and QMDs or R Markdown files. That’s still your responsibility. I think it still makes sense to be starting clean sessions again to ensure that you do have all that information tracked correctly.

![The console shows the script sourced and 12 KB downloaded. The environment contains a population table with 65 observations and two variables, and the Parquet file is listed in the Files pane.](images/01415.jpg)

Saved script run after a session restart

**Libby Heeren:** Instead of you putting the code in an R file, it’s an agent putting it in the R file. For anybody who wasn’t here in the very beginning, it did ask Hadley’s permission to do that. It was like, “Hey, can I write R code?” And Hadley was like, “Yes, you can write R code.”

**Hadley:** Next set of questions.

Since I’ve restarted this session, it’s going to do this again. It’s going to ask me for permission again. I think currently it’s always asking you for permission and you’re like, “Go ahead and do it, I trust you.” That’s something we still need to, I think, do better at.

![Posit Assistant reads the README and runs glimpse on the New Zealand population data. The result shows 65 rows and two numeric columns: year and population.](images/01460.jpg)

Inspecting the population data before updating the README.

![The assistant shows an added data dictionary section for nz_population.parquet, including its source, description, column types and key context.](images/01472.jpg)

The README update is complete.

But again, everything I do in this, everything I learn, I want to record somewhere. Now my data dictionary has been updated. I’ve got this Parquet file. I’ve got the source, I’ve got the description, I’ve got the column types. I’ve got this key context, which I think is important. And then I’ve got this New Zealand population dataset.

![The README is open to the New Zealand agriculture dataset entry, which identifies its Parquet file, source and description. The assistant’s population-dataset addition remains visible alongside it.](images/01484.jpg)

The updated data dictionary in the README.

Again, I think good practice, I’m always restarting my R session, restarting my chat session, and now I can say, create a plot that shows how the ratio of sheep to people was. You can see, because I said in the `AGENTS.md` there’s a data dictionary in the `README.md`, it knows to do that. I’m going to start by reading the README, always a good sign. Then it’s going to look for sheep data again. Let’s pick total sheep.

![README.md documents the population dataset’s year and population columns and shows how to read the Parquet file. The console shows the restarted session sourcing the script and a dataset with 65 rows and two columns.](images/01508.jpg)

Population data dictionary and files

![The R session has restarted and the environment is empty. The README shows population data fields and code to read the Parquet file, while a new plot request is being typed in the assistant.](images/01520.jpg)

Starting a new plot request in Posit Assistant.

![After the R session is restarted, the environment is empty. The assistant begins by reading README.md, then says it will check what sheep data is available.](images/01532.jpg)

Starting a fresh request for a sheep-to-people plot.

![AGENTS.md instructs the assistant to read README.md for the data dictionary. The assistant reads it, then lists sheep measures; Total Sheep has 86 records.](images/01544.jpg)

The assistant checks the data dictionary and sheep data.

It’s done. It’s run a bunch of code and it’s created this plot. Again, this plot is ephemeral. You should think of this chat pane like you’re typing something in the console. If I want to keep this, I should say, make me a Quarto report about this. It’s going to give me a report. It offers the sections and I’m going to say go for it.

![The ratio fluctuates around 20–22 sheep per person until the early 1980s, then declines to fewer than five by 2025.](images/01558.jpg)

The assistant plots New Zealand’s sheep-to-people ratio.

![The outline covers an introduction, data sources, analysis, visualization and findings. The ratio plot remains visible beside it.](images/01586.jpg)

The assistant proposes an outline for a Quarto report.

It’s going to slap. That’s good.

![After the speaker replies “Go for it,” the assistant says it is writing sheep-to-people-ratio.qmd. Its response uses the Gen Z style requested in AGENTS.md.](images/01598.jpg)

The assistant begins writing the report.

**Libby Heeren:** Are you open to a pause to ask more questions?

**Hadley:** Yeah, let's do it.

**Libby Heeren:** We have some questions that have come in, mostly about Posit Assistant. One is from David: Does Posit Assistant also support skills files?

**Hadley:** I can't remember off the top of my head. I think either it does or it will do in the near future because it is skills files. The idea with skills files is instead of dumping absolutely everything into one giant agents file, the skills work something like that: if you need to know how to do a linear regression, need linear regression by—

![Posit Assistant says it saved a Quarto report. The editor shows the report’s title and HTML settings, alongside the declining ratio plot.](images/01624.jpg)

Generated sheep-to-people report

Then Posit AI will only read that if you need to do a linear regression. That's, in a nutshell, all skills is. It's like a reference to a Markdown file that will get read on demand.

**Libby Heeren:** Perfect. Megan asked, were we always able to add `AGENTS.md` in Positron too?

![RStudio shows four project instructions in AGENTS.md; the temporary linear-regression reference is no longer visible. The assistant’s completed report message and ratio plot remain on screen.](images/01670.jpg)

AGENTS.md open during a question about Positron

**Hadley:** Yes, always in the scheme of AI, that's like a month. Yes, this has always been true.

**Libby Heeren:** So much is changing so quickly in the world of AI assistants that always is maybe a few weeks ago when things started. Another one is from Becca: Did Hadley choose the name agents, like `AGENTS.md`, or does each session have an agents file similar to having a README?

**Hadley:** `AGENTS.md`—I'm blanking on the convention. This is a convention that lots of different AI agents will look in. Posit Assistant definitely will. I think if you use Claude Code in the terminal, it will also look there. If you use Codex or Gemini, a lot of these other ones are standardizing on this `AGENTS.md` file because for a while, a long, long time ago in AI times, it looked like you'd have a `CLAUDE.md`, a `GEMINI.md`, a `CODEX.md`, and then people decided that that was ridiculous and we should have one kind of MD.

But I do think this idea of telling it to read your README is a good principle because if the README is aimed for humans, most of that context you want the agent to have as well. I think one of the things that LLMs make us do more of that is good for us and we always should have been doing more is writing down more of these assumptions, being very clear, so when we're both working with our AI collaborators and our human collaborators, everyone knows what we're talking about, we're all on the same page.

**Libby Heeren:** Great. We have so many more questions, but let's go forward in our code a little bit and then we'll stop and do some more questions.

**Hadley:** Let's fix one thing that drives me bonkers about AI-generated code, which is—this is the type of thing you can put in your agents file, your pet peeves. Now I can say fix the thing. Then hopefully this will be like, yep, okay. It's going to propose a change and it's going to delete that. Thank you. It's also nice, it's always going to apologize for screwing up even if it didn't do anything wrong.

![The AGENTS.md file says not to use theme_minimal(), but the console shows it in the plot code. The assistant chat contains the request “Fix the theme.”](images/01829.jpg)

Asking the assistant to fix the plot theme.

![The assistant apologizes for overlooking the instruction and shows a deletion of theme_minimal() and related theme settings from the report.](images/01841.jpg)

The assistant proposes a theme correction.

![The visible diff removes theme_minimal() from the sheep and human population plots. The assistant says it removed all such calls and apologizes again after being thanked.](images/01853.jpg)

The assistant removes the theme calls.

I've got this QMD. This is the thing that's going to persist over time. I don't love the fact that it's added all of this text, but I do like the fact that it's talked about the data sources. The data prep was pretty simple. It extracted the sheep data, aligned it with population data, which is interesting. It made this decision to add one, which is probably—maybe you should be taking the middle, do some kind of linear interpolation. I don't think that's going to change the message overall, so I'm not going to care about that.

![The QMD source opens with a title about the decline of New Zealand’s sheep-to-people ratio and HTML output settings. A background job is processing the report preview.](images/01865.jpg)

Previewing the generated Quarto report.

![The QMD source is open beside the rendered report, which includes an AI-generation notice, an introduction and a Data Sources section. The assistant chat uses slang, while the visible report introduction uses formal prose.](images/01877.jpg)

The generated sheep-to-people report in RStudio.

![The report shows six rows of sheep counts and explains that population years are shifted forward by one to align with agricultural fiscal years ending in June. The code uses mutate(year = year + 1).](images/01889.jpg)

Preparing sheep and population data.

![Below the year-shifting code, the resulting table lists population figures for 1961 through 1966.](images/01901.jpg)

Aligned population data in the report.

**Libby Heeren:** Is any of the stuff that I put in this report in Gen Z speak, or is it only what it's returning to you in the chat?

![The report joins sheep and population data by year and divides sheep by population; the displayed ratios range from 20.2 to 21.8 for 1961–1966. The chat at left uses slang, and the console shows a plot subtitle beginning “no cap.”](images/01921.jpg)

Calculating the sheep-to-people ratio.

**Hadley:** Oh, interesting. I don't think it is.

![The report preview summarizes the decline in New Zealand’s sheep-to-people ratio in conventional prose, while the assistant’s chat uses slang. The console separately shows a plot subtitle containing “no cap.”](images/01925.jpg)

Comparing the report with the assistant’s chat.

**Libby Heeren:** I'm curious.

![The plotted ratio fluctuates around 20 sheep per person until the early 1980s, then falls below five by the 2020s. The subtitle uses the phrase “no cap,” and the assistant says it removed theme_minimal() calls.](images/01928.jpg)

A Quarto report charts New Zealand’s sheep-to-people ratio.

I don't see any no caps. I don't see any fires.

**Hadley:** That's disappointing.

I think what happened, however, is you'll see that if we scroll up here—oh, it used a skill. It must support skills because there are some baked-in skills. One of those skills is the Quarto report skill. I suspect all of this skill probably says something about the language. Let's see if I can—

![The findings describe declining sheep numbers and steady human population growth in formal prose. In contrast, the assistant’s report-generation message says “lowkey this is gonna slap.”](images/01938.jpg)

The report’s findings and the assistant’s response.

![An expanded entry labeled “skill: quarto-report” shows the start of instructions titled “Creating Reports,” followed by an ellipsis. The assistant’s proposed report outline appears below.](images/01950.jpg)

The Quarto report skill in the assistant’s history.

This is the skill used for creating reports. I bet—oh, that's a bug. It doesn't show the whole thing. It just does the dot dot dot anyway. I bet there's something in there, but we can override that by being more explicit.

![The assistant’s skill display ends in an ellipsis, while the editor shows instructions for creating Quarto documents or Jupyter notebooks. The rendered sheep-to-people report remains visible on the right.](images/01962.jpg)

Inspecting the report-creation skill in RStudio.

**Libby Heeren:** While we are pausing for a ridiculous, unhinged reason, let's ask some more questions. Also, hey, Garrick. Garrick's in the chat. Garrick Aden-Buie. Let's hop over and check out what we've got. Noor had asked, can Posit Assistant create an `renv` as well? Would you use an R environment, `renv`, with Posit Assistant?

![The assistant has removed theme_minimal() calls and replies in slang, but the report preview still uses formal language. A new message asks it to fix the report’s wording.](images/01989.jpg)

Requesting Gen Z slang in the report.

![The assistant acknowledges that the report was too formal and displays edits to the Quarto file, including changing “long been iconic” to “been lowkey iconic” in the introduction.](images/02001.jpg)

The assistant revises the report’s wording.

**Hadley:** That's a good question. I would imagine it could. I'm going to tell it to use Gen Z dplyr too, so we've got a fully Gen Z-compliant report. I don't know. We'll let it finish creating this report, but I bet if you use—

![The assistant reports that it has added Gen Z slang, and a new prompt asks it to switch to genzplyr. The visible report attributes the falling sheep-to-people ratio to declining sheep numbers and a growing human population.](images/02019.jpg)

Requesting genzplyr for the report.

![Visible code edits replace filter() with yeet(), select() with vibe_check(), and mutate() with glow_up(). The report preview on the right still shows the earlier findings.](images/02044.jpg)

The assistant changes the report’s dplyr code.

**Libby Heeren:** Oh my goodness.\
**Hadley:** I'm going to redo the report. Oh, it didn't. I need something.\
**Libby Heeren:** You need to install—\
**Hadley:** Gen Z dplyr is not part of my day-to-day workload and is—

![The assistant’s code diff replaces summarise() with no_cap() and mutate() with glow_up(). The viewer still displays the report’s findings on New Zealand’s declining sheep-to-people ratio.](images/02056.jpg)

The report is updated to use genzplyr.

![An error says there is no package called genzplyr. An installation command is being entered in the console.](images/02068.jpg)

The report fails to render.

**Libby Heeren:** It's not?

![The console shows pak installing genzplyr from GitHub, while the earlier missing-package error remains visible.](images/02077.jpg)

genzplyr is being installed.

**Hadley:** It's not part of the tidyverse.

![The console confirms that genzplyr was installed; the viewer still shows the earlier rendering error.](images/02080.jpg)

The package installation completes.

**Libby Heeren:** Isabella's cat entered the chat.

![Posit Assistant says the report now uses genzplyr and is functional, but the render stops at 42% because it cannot find the function `mutuals_only()`.](images/02082.jpg)

The converted report fails to render.

Oh my gosh.\
**Hadley:** Oh no, it's failed. AI has failed.

**Libby Heeren:** Oh, it's okay. It's still in beta.

![The editor shows `mutuals_only()` in the code that calculates the sheep-to-people ratio, while the render error remains visible.](images/02092.jpg)

The missing function is located in the report code.

**Hadley:** This is a good reason as to why using Git with these AI assistants is so important, because I've got no way to roll back to a version that worked. It's going to have a go at converting it back, but it's not like rolling it back in time. It's translated dplyr to Gen Z dplyr and now it's translating Gen Z dplyr back to dplyr. You can imagine how errors are going to potentially propagate.

![The assistant’s earlier diff replaces dplyr verbs with genzplyr equivalents; the editor and preview still show the missing-function error.](images/02109.jpg)

The failed conversion remains open in RStudio.

![After a request to roll back to regular dplyr, the assistant starts editing the file, with a visible diff removing `library(genzplyr)`. The previous render error remains on screen.](images/02121.jpg)

Posit Assistant begins converting the report back to dplyr.

![The assistant’s edits replace Gen Z-style verbs with dplyr verbs, but rendering stops at 42% because the function mutuals_only() cannot be found.](images/02133.jpg)

The report fails while the assistant converts code back to dplyr.

**Libby Heeren:** Propagate, yeah, for sure. Brent had asked, is Claude also the best for Python code? What a good question. I think Isabella tried to answer this one in the chat, but I would love to hear from everybody what they think is the best for each of the languages that they use. Hadley, do you have any—

![The edited code uses inner_join() and mutate(), and the assistant says it restored regular dplyr verbs. The visible render error now says glow_up() could not be found at 84%.](images/02145.jpg)

The assistant reports completing the conversion.

**Hadley:** I don't know if it's best, but I have strong opinions about R code. I do not have strong opinions about Python code. I'm sure it's good enough. I'm sure it's really good. I'm sure it's fine.

**Libby Heeren:** I find it's fine. I find both Claude and GPT are pretty good at writing Python code. I find that Claude is probably better at writing R code than GPT, though.

![The assistant’s edits replace genzplyr-style functions including no_cap() and glow_up() with summarise() and mutate(). The console still shows a rendering error saying it could not find glow_up().](images/02168.jpg)

The report code is changed back to standard dplyr.

Tony had asked, if you add a behavior or a requirement to `AGENTS.md`, does it take on the fly as you continue prompting or do you need to restart or refresh something at some point in order for it to reabsorb the stuff that you've added to `AGENTS.md`? I love this question because I have the same one.

![In the existing chat, the assistant says it saw a memory-file instruction not to use theme_minimal() and shows an edit removing it. The report preview displays calculated sheep-to-population ratios.](images/02193.jpg)

The assistant responds to a request to fix the theme.

**Hadley:** We saw an example of that because remember I changed the agents file to say do not use this and then in the same chat session I said fix the theme. And you can see, I literally saw the memory file—I'm gaslighting Posit AI here, right? Because at the time it wrote this code, it didn't know I didn't want it to use `theme_minimal()`.

![The file explicitly says not to use theme_minimal() or override the defaults. Beside it, the assistant acknowledges that instruction and removes the theme from the report code.](images/02205.jpg)

The AGENTS.md instructions are shown alongside the chat.

But because the agents file gets reinjected at the very top of the chat history as part of the system prompt every single time, it feels bad for messing up. You do not need to restart the chat. But obviously it's only this agents file—it isn't going to reread the README every time, so you'd probably have to ask it to do that, or it might figure that out if there's a dataset.

**Libby Heeren:** Okay, great.

We have one more question from Anna, but I think that it will move us forward in our code because she had asked, what if you asked the agent why something happened? Why did that ratio fall off? Because she was saying, my guess is that, would it look on the internet? Would it go try to Google why did the ratio fall off?

**Hadley:** I'm going to give you my prediction, and then we'll see what it does. I think it's going to guess. It's going to use its background knowledge—it's going to hallucinate an answer. We're not going to know which is which, but let's ask it.\
**Libby Heeren:** But it's not going to write Bayesian code to do a whole causal analysis for us, probably.\
**Hadley:** And we don't have the data for that, so let's see.

![The chat asks, “Why did the ratio drop so precipitously?” The report with the ratio and decline remains visible beside it.](images/02297.jpg)

The question is submitted to the assistant

It's a good place to start. Is it because the sheep population decreased or the human population increased?\
**Libby Heeren:** It's sticking to the data, we think, at this point.

![Code calculates decade averages for the ratio, sheep population, and human population. The results show average sheep numbers falling after the 1980s while the human population rises.](images/02309.jpg)

The assistant summarizes the data by decade

**Hadley:** It's sticking to the data here. It's digging into the data, and then it says, “Look at key years.” It picked 1982, 1985, 2000, and 2025. I've got no idea why it picked those years. Not evenly spaced. Very not evenly spaced. And then it tells me that the 1980s were a turning point.

![A table compares selected years from 1982 to 2020. The assistant attributes the sheep decline to factors including agricultural subsidy reforms, wool prices, dairy conversion, and land use changes; the speaker treats these explanations with caution.](images/02322.jpg)

The assistant offers possible explanations

It's doing some peak. Now it's giving me some speculation. Economic reforms. Now this is like, is my New Zealand historical knowledge of sheep agriculture up to this? I think that's correct. I know that New Zealand agriculture used to be heavily subsidized by the government, and then they dropped those subsidies in favor of more free-market economics. I have no information about the global wool market.

This is a question. Dairy conversion and land use changes. This seems a little implausible to me because sheep are fine on steep hills. Most of the sheep country in New Zealand are pretty steep hills, and you can't put cows on steep hills. I'm skeptical about this, but again, no expert.

![The response claims some sheep farms became dairy farms and some hill country went into forestry or other uses. A suggested follow-up asks whether dairy cattle numbers rose as sheep numbers fell.](images/02399.jpg)

The assistant’s proposed explanations and follow-up questions.

But I could say, let's see if we've got some data here. Look at the dairy cattle numbers to see if they rose as sheep fell.

![The suggested follow-up has been submitted to Posit Assistant; no answer is visible yet.](images/02427.jpg)

A request to compare dairy cattle and sheep numbers.

**Libby Heeren:** I think it's important to point out as we're going through this that if you did not know how to code in R, you would not be able to filter through and quickly look back at the code that Posit Assistant is writing and tell whether or not it's BS. Whenever somebody asks me, “Do I still need to know how to code?” I always say yes, because even if you are using an LLM, you have to be like you're training an intern right now. You're training a wildly talented intern who is super unhinged and chaotic, and you still have to look at everything that they do.

![The assistant runs R code to filter, count and sort measure names. The result lists 13 measures, including total beef cattle, total cattle and total dairy cattle.](images/02433.jpg)

Posit Assistant searches the agricultural data for cattle measures.

![In RStudio, generated R code and a dual-axis plot show New Zealand sheep numbers falling after the 1980s while dairy cattle numbers rise. The open AGENTS.md file includes instructions on packages, style and plotting.](images/02445.jpg)

Posit Assistant produces a sheep-and-dairy comparison.

![The response reports 68.8 million sheep and 2.97 million dairy cattle in 1980, versus 26.0 million sheep and 6.20 million dairy cattle in 2020. It also offers an explanation for the shift.](images/02457.jpg)

The assistant summarizes the livestock trends.

I figured I would ask your opinion on that, Hadley. Do you still need to know how to code in 2027?

![In RStudio, the assistant calls a dual-axis sheep and dairy cattle plot a “smoking gun.” Sheep numbers fall while dairy cattle numbers generally rise. The open AGENTS.md file requests a Gen Z accent and emoji.](images/02469.jpg)

Posit Assistant analyzes New Zealand livestock trends.

**Hadley:** Just on the unhinged intern, yes, this is an unhinged intern, that thing. This is not literally the smoking gun. This is showing that there are lots more. Does using caps lock increase the likelihood that the LLM is going to listen to your `AGENTS.md` file? No, there's a lot of mythology around this.

![That phrase is highlighted in the assistant’s enthusiastic description. The adjacent graph shows opposing livestock trends on separate vertical scales, while AGENTS.md contains an instruction in capital letters.](images/02481.jpg)

The assistant calls the plot a “smoking gun.”

![Below an uppercase instruction not to use theme_minimal(), a new line begins “DO NOT EVER.” The assistant’s “smoking gun” claim and the dual-axis livestock plot remain visible.](images/02493.jpg)

Hadley edits the assistant’s instructions.

People have said, “If you use a double Y axis, I will fine you $200.” There's all this mythology around—

![The new instruction says in capitals not to use a double y-axis. A following line about using one is still being typed; the existing sheep-and-dairy plot remains visible with two vertical axes.](images/02523.jpg)

A prohibition on dual-axis plots is added to AGENTS.md.

**Libby Heeren:** Oh my gosh, do LLMs have loss aversion?

![In RStudio, the instructions twice threaten a $200 fine for using a double y-axis. The chart nevertheless plots sheep and dairy cattle against separate y-axes.](images/02533.jpg)

A double-axis chart despite instructions against it.

Good luck trying to use a double axis in ggplot anyway.\
**Hadley:** It's built to stop you.

**Libby Heeren:** I know. It's built to stop you, and it still did it. Anika was saying, “I'm enjoying Hadley's sheep knowledge.” Me too.

**Hadley:** Who knew? Who knew I had so much sheep knowledge?\
**Libby Heeren:** I have secret cattle knowledge too because my family owns a cattle ranch.\
**Hadley:** See, there's another. Doesn't want to be fined $200.

![The assistant acknowledges using a double y-axis and says it will fix it before being fined $200. The original dual-axis chart is still visible.](images/02554.jpg)

The assistant responds to a request to fix the axes.

People have done it. You can also do the opposite.\
**Libby Heeren:** Like David says, “Caps lock does not make a difference to the AI, but it sure feels better to use them sometimes.”

![Sheep and dairy cattle now share a scale in millions of animals. The sheep line falls from its 1980s peak, while the much lower cattle line rises modestly.](images/02566.jpg)

The chart is redrawn with one y-axis.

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

![The New Zealand sheep population falls from a peak near 70 million to around 24 million, while dairy cattle rise from roughly 3 million to 6 million. The lines do not cross.](images/02665.jpg)

Sheep and dairy cattle on a shared scale

In the context of millions of animals.

![The shared y-axis makes the difference in magnitude clear: dairy cattle remain below 7 million even as sheep numbers decline by tens of millions.](images/02668.jpg)

Comparing animal populations in millions

**Libby Heeren:** I wanted to do a quick shout-out because John in the chat had given a shout-out to Jenny Richmond, who submitted this dataset. If you do not know John Harmon, John Harmon is the one who is doing all the stuff behind the scenes, making the TidyTuesday repo work and what it is. He does a massive amount of work. Huge round of applause in the chat and the internet in general for John and all the work that he does.

![The sheep and dairy cattle chart remains visible while a new prompt asks Posit Assistant to plot the ratio over time.](images/02687.jpg)

A request to plot the ratio over time

Jenny Richmond has submitted so many datasets to TidyTuesday. She might have the record number of times I've seen the same name come up as a curator. Thank you so much to Jenny. Also, Jenny's a delight. If you get to talk to her and meet her, do that because she's amazing and fun. She is also in New Zealand, so super close-to-home data for her.

![The ratio dips to about 0.04 around 1980, then rises to nearly 0.25 by the end of the series, with particularly steep increases after 2000.](images/02699.jpg)

Dairy cattle-to-sheep ratio in New Zealand

I also wanted to let you guys know that we're going to have John Harmon here with us at the Data Science Lab. He is going to be here on March 10th talking about how to submit a TidyTuesday dataset. He put together some curation functions for TidyTuesday so it's so much easier to submit now. We're all going to get together and submit datasets after that, y'all, right?

![The ratio dips in the early 1980s, then climbs from around 0.05 to nearly 0.25 by 2025. The code calculates dairy divided by sheep, while AGENTS.md now contains several instructions against using a double y-axis.](images/02733.jpg)

Dairy cattle-to-sheep ratio in New Zealand.

Back to you, Hadley. I had a question in the chat from Russ that was like, could Hadley have done this faster without an LLM? What do you think?

**Hadley:** This is the blog. I'll Slack that to you as well so you can share it. But this is an interesting experiment with all these ways of offering a tip. I think there's a bunch of threads further down, like threatening to kill it, give it COVID-19, make it gain weight, fire it. It turns out these mostly don't do anything, but it's a fun analysis.

**Libby Heeren:** I love it. Oh, and also John wanted to point out there are people who have submitted way more. Tom Mock started TidyTuesday. John does a billion of them. And then also Tracy Teal. We have internal contributors and outside contributors. We're so thankful for all the work that all of you do.

**Hadley:** In this case, could I have done this faster with an LLM? Probably. I wanted to show you one case. I did another TidyTuesday—

**Libby Heeren:** Your screen dimmed a little bit. Oh wait, it's come back. There we go.

**Hadley:** Oh, that's weird. I looked at the previous TidyTuesday, which is the astronomy picture of the day. One of the things I did with it is a clustering, a text clustering on the image descriptions. I could have figured this out eventually, but getting something that quickly gave me the results without me having to remember all the details of how do I use tidytext to do text clustering, that was super appealing.

![A Quarto document titled “Clustering APOD Themes with Text Mining” shows setup code loading tidyverse, tidytext, and nanoparquet.](images/02844.jpg)

Opening the Astronomy Picture of the Day text-mining analysis.

![The document reads a parquet file and describes analyzing image titles and explanations. The next section begins by breaking titles into individual words.](images/02856.jpg)

Overview of the APOD text analysis.

![The visible code checks for the tglkmeans package and falls back to base R if it is unavailable. A Quarto preview is processing the document and shows 29% progress.](images/02868.jpg)

Rendering the APOD clustering document.

I want to show, it chooses the number of clusters.

![The report describes using k-means on a document-term matrix built from the 100 most common words, followed by a section on choosing the number of clusters.](images/02892.jpg)

The clustering report opens in the Viewer.

**Libby Heeren:** As a reminder, this is last week's analysis, right?

![The plot compares two through eight clusters. The score peaks at five clusters and is lowest at three; its subtitle says higher scores indicate better-separated clusters.](images/02901.jpg)

Silhouette scores for different cluster counts.

**Hadley:** Oh, this is a couple of weeks ago now. But when you do cluster analysis, you have to choose the number of clusters. There's a bunch of heuristics. But I think whenever you do cluster analysis, you want to do a little bit of experimenting. Like, are my results robust to different numbers of clusters? What I did, I was like, make me a Shiny app that lets me explore that.

![The plot shows average silhouette width for two through eight clusters. The score peaks at five clusters and is lowest at three.](images/02904.jpg)

Comparing silhouette scores for different cluster counts.

**Libby Heeren:** This is one of my favorite uses for Shiny apps, y'all. I make apps all the time that let me step through something and look at it. Like one time I was doing a little project where I was classifying Bluesky posts.

![The app script loads the astronomy data, tokenizes descriptions and removes stop words. The console shows that the app is listening on a local address.](images/02933.jpg)

The cluster-explorer Shiny app starts.

I was like, I'm going to pre-classify these with an LLM, and then I want to build a Shiny app and have the Shiny app feed me each one and tell me what it had assigned it, and then I can decide whether or not it was something. I was trying to classify replies versus posts. Just basic stuff to see if I could do it.

It was amazing.\
**Hadley:** The ability to write a Shiny app like this in two or three minutes, this is really cool. Like, yes, I could have written this Shiny app. I probably never would have before because it would have felt like the cost-benefit tradeoff wasn't there.

But now, just give it a go, and with an LLM, it's not a super complicated Shiny app, and that's fine.\
**Libby Heeren:** It's a throwaway, so it doesn't have to be pretty. James Wade's talk at Posit Conf last year was about this: throwaway Shiny apps, why you should build them and throw them away.

**Hadley:** Because the cost of writing a bunch of R code is now much cheaper than it ever was before. Yeah, do it.

That reminds me of the question asked earlier that I don't think I answered, which is: does it still make sense to learn how to code in 2026?

![The assistant pane is open beside R code that loads packages, reads a Parquet dataset and begins tokenizing text. Project files and console messages are also visible.](images/03011.jpg)

RStudio with Posit Assistant and a clustering app script

**Libby Heeren:** Yeah, Ben had asked that again in the chat. I want to hear Hadley's answer to that.

**Hadley:** I want to say, yes, I think understanding code is still really important. I do think the tradeoff between the ability to read code and ability to write code has changed because now we can generate so much code quickly with an LLM. Your ability to read that code quickly, figure out, understand what it's doing and if it's the right thing, and then either make small tweaks by hand or tell the LLM to fix it. But if you don't know what it's doing, that just seems like such a dangerous place to be in.

![The editor shows data preparation code beside the idle Posit Assistant pane as Hadley discusses the importance of reading and checking LLM-generated code.](images/03041.jpg)

Clustering app code remains open in RStudio

To do a good cluster analysis, you still need to understand, oh, the number of clusters is really important. There's no magic way to figure out the correct number of clusters. You have to know the LLM will just give you some decent answer. You need to go and interrogate that further.

![The script loads APOD data, tokenizes explanations, removes stop words and counts the remaining words. The Posit Assistant panel is open alongside it.](images/03057.jpg)

RStudio displays code for a text clustering explorer.

![The script defines a sidebar for the APOD Text Clustering Explorer. A slider for the number of top words ranges from 25 to 500, with a default of 100; the cluster-count control is not visible.](images/03069.jpg)

Code for clustering controls

Still that subject matter knowledge, that ability to read code, that ability to go in—let's see if I can quickly switch back. You still want to create these datasets, and the ability to go in there and modify them directly is super important because being able to type a one instead of a two there, that's much lower effort than saying to the LLM, hey, can you please go to this specific plot and make this change for me?

![The slider’s numeric limits, default and step are visible directly in the code, illustrating the kind of precise setting a user could change by hand. No edit is shown.](images/03094.jpg)

Editable slider settings in the app script

One of the advantages of code is that it's precise language. LLMs are great at going from your vague human language to this precise code language. But if you already have that precision in mind, trying to tell an LLM what to do in human language to make a precise change, that's inefficient.

![The current ratio is selected with slice_max(year, n = 2), illustrating the small parameter the speaker discusses changing directly.](images/03138.jpg)

R code selects peak and current sheep-to-people ratios.

I think code is still important, but your ability to write code, I think, is less important than it used to be. Your ability to read code is still more important, and your ability to ask good questions, even more important.

**Libby Heeren:** I will say we have two minutes left, and I would love to end with one more philosophical question from Ben because I've been thinking about this a lot, which is: if one of the best ways to learn how to read code is to write code, what's going to happen if we're writing it less?

![The current-ratio selection now reads slice_max(year, n = 1), changed from n = 2 in the previous screenshot.](images/03172.jpg)

The ratio calculation remains open as the discussion turns to learning code.

**Hadley:** Yeah, I don't know. We're going to have to learn new ways, make new tools, new ways of doing this. I think one of the things that's always intrigued me, I read this article maybe 10 years ago about a Master of Fine Arts in programming.

I don't know, I can't remember if this was a real program or just speculation, but this idea: when you go and become an artist, you spend a bunch of time—obviously you spend a bunch of time making art, but also looking at the work of old masters and attempting to copy that by hand.

![The editor selects the peak ratio and most recent year, then calculates the percentage decline between them. The Posit Assistant panel is open but has no conversation, and Hadley appears in a small video inset.](images/03211.jpg)

RStudio with a sheep-to-people ratio analysis open.

And of course you could take a photograph of a famous painting, that's going to give you an exact reproduction, but that recreating it by hand, the things you do in art and design programs where you collectively talk through things, I think all of these skills, we're going to have to figure out how to apply them to data science and programming today, super duper important.

**Libby Heeren:** All right, wonderful. We have literally one minute left, so I will say let's wrap up and everybody say thank you to Hadley for joining us. This was so much fun.

If you want to sign up for the waitlist for Posit AI stuff, Nick has put that in the chat, posit.co/products/ai. You can sign up for the waitlist for this private beta for the tool that Hadley is using.

And then of course, if you would like to go explore all of the AI tools in Positron, those are all open for you to explore. You can go check those out right now. Thank you so much for joining us. This was a lot of fun.

I hope that you will join us on March 10th with John Harman, who is going to help us learn how to submit TidyTuesday datasets. Don't forget that on March 3rd we are not meeting, but there is going to be a webinar with Satish from Johnson & Johnson, who's going to be talking about the IT perspective of scaling Positron into Johnson & Johnson as an all-in-one IDE where everybody can be happy using the tools they want to use. All right, Hadley, thank you so much.

**Hadley:** Can I add one quick extra plug for Posit AI right now? That is, it's currently a free beta because we're trying to understand what's helpful for people. And so it is free.

If you do want to learn a little bit of AI-powered data analysis with no money down, at least for a little while—we can't do this forever because we are a business—but at least if you want to get your toes wet in AI-supported, empowered data science, Posit AI is a great way to do that right now.

**Libby Heeren:** All right, fantastic. I will see everybody on Thursday at the Data Science Hangout. I will also see you next week at R/Pharma, where I am going to be with Domi Pack doing a trivia thing. If you are attending R/Pharma, I'll see you there. Bye, everybody.

See you on Thursday and see you next week. Bye.
