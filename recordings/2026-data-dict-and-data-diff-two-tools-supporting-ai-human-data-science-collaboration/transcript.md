# data-dict & data-diff: two tools supporting AI-human data science collaboration

Thanks, Mina. So today I wanted to talk about two new tools that I've been working on recently, data-dict and data-diff. But before I do that, I want to just give a little bit of motivation. And I think everyone's aware now, the genie's out of the bottle, that programming has fundamentally changed in basically an irrevocable way, and we all have to deal with that now.

And for me, this has led to quite a lot of soul searching, like, what is my role in this new world? Does good software engineering still matter? Does it really matter if we have packages that are designed to make humans as effective as possible?

And as part of that thinking, one of the things I've been thinking about a lot is what's the difference between a data scientist and a software engineer? Because from the outside, we look pretty similar. Most of the time we're just sitting in front of our computer, typing code into the computer, or typing prompts into Claude now. But I think there are some pretty fundamental differences that mean that the impact of AI and agentic workflows hit a little differently for software engineers versus data scientists. So I wanted to go through some specific differences that I think it's useful to know about.

And the first one: when you're doing software engineering, you typically get to define the problem that you're trying to solve. You get to define what you're trying to do, what you want, and often you can tell if you've succeeded in that goal or not, and you can often even automate that to come up with unit tests. So as I said, it's easy to tell if you've solved the problem, and you're allowed to try as many times as you like. And in fact, trying lots of different things and picking the best one is often the right way to attack a problem.

Data science, though, we're trying to uncover some underlying truth about reality. However imperfect our tools are, that is what we're trying to do. We're trying to find out something about the real world. And we can never really know if our answers are correct. We can only assess the process.

Maybe we can do simulations and see if for some made-up scenario our process gets us what we want, but we can never tell for real life, have we actually got the true answer? And then finally, for doing data science, you can't just keep asking different questions of the data again and again and again and again and again. You shouldn't torture the data until it confesses to something.

So I think that means the agentic workflows are a little bit different for data scientists and software engineers. For data scientists, we still need to be reading code because that's the only way we can assess if the process is okay, whereas when we're doing software engineering, maybe we can sit back a little bit more and let our agent work a little more autonomously.

And so what does that mean for data science? What are some of the challenges we might want to tackle? And I want to talk about these classic challenges because I think many of them remain the same today.

And so the first challenge is, do you and your colleagues have some shared mental model of the data? As you learn something about your data, how do you communicate to your colleagues and vice versa? And then even when you're writing code by hand, how do you know it actually did what you wanted? So these new challenges aren't that different, right? How now do you and your colleagues and your agents build up some sort of shared mental model, and did the code that your agent wrote do what you wanted?

So how do you solve these challenges? Well, I've come up with two pretty profound solutions. First of all, you should write shit down, and then you should look at how shit has changed. And so these are the two tools I want to talk about today. Data-dict helps you write shit down, and data-diff helps you look at how shit changed.

So the idea of data-dict is it's a YAML specification that lets you record facts about the data. So here we've got a dataset, one table about otters. We've got some columns. We can describe the types of those columns, what we know about those columns in text, and we include some examples. Examples are great for both humans and agents. They help us write the correct code on the first attempt.

We also want to describe how tables are interconnected. Most analyses require joining multiple tables together. We want to be able to describe that. And then finally, most problems involve some domain-specific terminology. So having a glossary where you can explain those technical terms to the people you're working with and your agents that you're working with is really important.

And the first thing that you get with data-dict is if you've written your code down in this YAML, now you can tell your agent to read that, and you can also turn that into a beautiful website that you can share with your colleagues. And that website mixes the metadata that you've provided in the YAML file along with the data from the actual data you're working with in order to generate some histograms so you can see what's going on with the data, how much is missing, how much is distributed.

And to achieve this, the specification is coupled with a command-line application called `data-dict` that does a whole bunch of things. But one of the interesting things about it is it's self-contained. It actually contains the specification itself, and it contains skills that agents can use. And what this means is it's really easy to get started with a data dictionary.

I think we've always known it's good to get the stuff out of your head and onto plain text format, but it's often been hard to get started in the past. And now you can just tell your agent, “Hey, use this CLI to document this dataset. You might want to read this existing dictionary.” And then the agent will look at the documentation for the CLI, read about it, pull up the skill, and start to create that dictionary for you.

And that skill includes some prompts that use other tools in data-dict that help the agent just see what's going on in the data at a very high level. I've spent a lot of time making these beautiful command-line histograms, probably way too much time, but they are there. And the skill encourages the agents to be critical.

So you can see one of the things when I asked Kimi K3 to create this data dictionary for me, it noticed, “Hey, there's a variable called `pup_lgth`.” Well, that's listed as kilograms, but that's obviously centimeters. And it also leaves you with to-do items in your data-dict YAML file so that this one points out, “Hey, this looks like a numeric column, but it's recorded as a string. You need to figure out what's going on there and fix that.”

And then once you've done that, once you've created the data dictionary, the CLI also comes with a bunch of tools to ensure that the data and the dictionary are consistent, and it's going to give you nicely formatted error messages that tell you exactly what's going on. And on top of that, data-dict includes this pretty rich constraint system which lets you declare things that you know to be true or should always be true about the data, designed with the idea that when you're getting data from other people or when you're pulling data as part of a bigger workflow, you want to be able to quickly validate the data against your expectations so you don't silently produce incorrect results.

And data-dict allows you to express those constraints in SQL, in R, and in Python-like code. I say “like” because data-dict is standalone. It implements a simple SQL, Python, and R parser that allows you to express a pretty wide range of the types of expressions that you want to do when you're working with individual columns.

And when those constraints are violated, again you get a beautiful HTML report inspired by Point Blank that's going to tell you exactly what went wrong with your data. Of course, as well as this beautiful report, there's also a bunch of not-so-beautiful JSON logging that will go into other automated systems, but also I've tried really hard to make something that is appealing to human eyeballs as well.

And data-dict leads to what I think is a pretty nice workflow for data cleaning because now you can ask an agent to do your data cleaning for you, and it's going to make changes to three things. It's going to change the code, it's going to change the metadata, i.e., the data-dict YAML, and it's going to change the data itself. And by looking at all three things, it's much easier to convince yourself that the agent has done what you wanted than just by looking at any one of them alone.

So let's look at a couple of examples of that that I encountered while cleaning up this otters dataset.

So here I noticed one of the columns was a column called `date`, but it just contained a string, not a real date. So I told the Posit Assistant, “Turn this date into a proper date column.” I can see the code that it wrote, which in this case is very simple, and I can also see how the metadata has changed.

And this is kind of a nice simplification to the metadata because we can see we no longer need to explain so much in text. We no longer need to explain that this is a string in ISO 8601, the one true date format. We now know that is the type of the data, and now we get the range of that data as well.

Or we can say, “Convert all of the sentinel codes to real missing values.” And I’m not going to show you all of the code here, but a little bit of the code looks like this. There’s a bunch of numeric columns where the missing values have been represented as `-9`.

And so this is quite a lot of code to read. Well, it’s not that complicated, but it’s a little bit of code to read. And so it’s really nice to also see how this has changed the metadata. Well, it’s removed some of the details describing how missing values are encoded. It’s fixed some of the ranges of the data.

And of course, whenever you’re encoding missing values as `-9` in a numeric column and you accidentally take a mean of that, you’re going to get a really bad result. You can see that’s better. We can see that some of the enums, or the columns with a fixed and known set of categories, now don’t need a special category for “not recorded.” And then finally, there was one column that appeared to use a zero to represent a missing value, and again we can move that description out of the text and into the data itself.

There’s just one problem. I said we wanted to look at the code, we wanted to look at the metadata, and we wanted to look at the data. So what happens if we open up that Parquet file in the diff viewer in Positron? We do not get something that is very useful.

And so that brings me to my next point, which is a new tool called data-diff, which is designed to look at two data frames—currently two Parquet data frames, but it’ll be generalized in the future—and tell you the semantic differences between them. And it’s going to display those differences interactively so you can look at different views of that, and hopefully we’ll build this into Positron eventually.

So if we remember that change I made to parse dates, we’ll see that change in the metadata first of all, that the type of this column has changed. And if we look at the values, well, in this case data-diff is smart enough to be able to say, “Well, it was previously ISO 8601 represented in text. It’s now represented in a real date.” So the type of the column has changed, but the values actually have not.

Or if we look at what went on when we converted those missing sentinels to real missing values, well, there were about 116,000 changes to individual cells, which we list all here, which is probably not what you’re going to want to look through by hand, but still potentially useful. And the interactivity here is useful because you can say, “Hey, well, let’s sort it by column instead.”

And the other thing that data-diff noticed is that there were some sets of columns that changed together. And I think that’s pretty interesting. Like here, every single time girth one was `-9` and we replaced that with a missing value, mean girth was also a missing value. And so we also get some hints into what’s going on in the structure of this data. There are some columns that have relationships that we probably want to know about and think about.

So to sum up, I’ve given you two important principles: write shit down and look at how shit has changed. I think these are timeless principles, but particularly useful today. And I talked about two tools that I’ve created along those principles.

And these tools have quite a lot in common. They’re both self-contained Rust binaries, so there’s no R or Python or SQL required, which means that they’re really easy to install everywhere, including in your continuous integration services. Both tools are really fundamentally polyglot. They’re designed to support data teams regardless of what language they’re working in.

I think this is important as the language you use becomes less important. We need to make sure our tools work regardless of what language you’re using.

As I mentioned, these are written in Rust. Do I know how to program in Rust? Not really, but fortunately Kimi K3 is really great at Rust programming. So this has also been my opportunity to experience kind of the agentic best practices, where I’m still looking at the code from time to time, but I have nowhere near as close a relationship to the code in these packages as I have historically. And that is both a little scary for me and at the same time also empowering.

It’s been really exciting to tackle problems in a fundamentally new domain. And one of the things that’s been really cool, particularly for data-diff, is I can find a cool research paper that talks about some technique for computing differences. I can tell Claude or Kimi to go and read that paper and then implement it for me.

And that’s something that I have done by hand in the past, and it would take me weeks to experiment with an implementation from a paper, making a large number of very stupid mistakes along the way. I’d invest weeks, and then potentially at the end of that, maybe the algorithm isn’t that useful. Now that iterative cycle happens much, much, much more quickly. I can try out a bunch of different algorithms and pick the ones that seem most useful to me for the specific problems.

I’ll also say these are both still very, very raw and under very, very active development, as you’ll see shortly. So active in development, in fact, that one doesn’t even have a website yet, and neither of them have logos, which is a particularly bad sign for packages that I work on.

So to sum up again, write shit down by using data-dict. Well, you don’t have to use data-dict, but at least write shit down. And if you want to look at how your data frames are changing, please take a look at data-diff. Thank you.

Right, we have time for maybe one or two questions. The first one is, YAML is pretty flimsy to type by hand. How much manual entry is expected for data-dict?

So I think YAML is a sweet spot: it’s human-readable, somewhat human-writable, it’s machine-readable, and it’s pretty token-efficient for agents. So I imagine you are going to be programmatically or agentically doing the bulk of that file, but you’re still able to go in and just type text in directly, make small changes. It makes a pretty convenient workflow.

Do you see data-dict as an enterprise-wide solution for metadata, or is it more scoped to specific projects or programs?

I am still struggling with that. I know that, for example, enterprises that use Databricks and Snowflake, they both come with tools for tracking some of this sort of information. But it also feels like for any project, any data science project, you are really getting to know a dataset pretty intimately, and you are going to discover things that are important to know for that analysis specifically that you’re going to want some way to record.

So my kind of vision for this is that eventually they will work hand in hand. You’ll be able to use data-dict to import whatever metadata you currently have, but then you can start to record your data science-specific metadata rather than the stuff that’s in your more generic data engineering platform.

Wonderful. Thank you very much.

Thank you.
