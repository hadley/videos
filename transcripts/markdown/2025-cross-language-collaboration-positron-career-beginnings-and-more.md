# Cross-language collaboration, Positron, career beginnings, & more

Hi all, thanks so much for taking the time to join us today. If we haven't had the chance to meet before, I'm Rachel, I lead customer marketing at Posit, and I also co-host our weekly data science hangout. I'm joined by my other co-host here behind the scenes, Libby.

I know many of you are already Posit customers, but just in case Posit is new to you today, Posit builds enterprise solutions and open source tools for people who do data science with R and Python. We are also the company formerly called RStudio, which is why my mug is the RStudio one, not the Posit one today. But I'm so excited to have you here for this special event today.

So I'm joined by Wes McKinney, entrepreneur and open source software developer focusing on data science tools and analytical computing. Wes is co-creator of the pandas, Apache Arrow, and Ibis projects, and currently principal architect at Posit. And I'm also joined by Hadley Wickham, chief scientist at Posit. Hadley builds tools to make data science easier, faster, and more fun. His work includes packages for data science like the tidyverse, which includes ggplot2 and dplyr.

So for today's session, this is going to be a casual chat for us all to ask questions and exchange insights with each other about cross-language collaboration. But we at Posit are also really excited to learn from you and to better understand how your teams work with both our free and open source projects, but also our professional products like Posit Workbench and Posit Connect.

So I do encourage you all to connect with each other here too in the chat. If you've been on our data science hangouts before, this is one of my favorite things: people getting to know each other through the chat. So if you want to briefly introduce yourself and say hi, maybe include your role, where you're based, something you do for fun, or feel free to share LinkedIn as well. The chat is yours to share resources with each other.

There were so many great questions submitted ahead of time, which I can definitely start with. However, today you can jump in too and ask questions that come up live and share your own experience. So you could put questions in the chat. If it's anything you want me to read out loud instead, you could put a little asterisk next to it. But we do also have a Slido link where you can ask questions anonymously too. And if I end up missing something, feel free to raise your hand on Zoom and we can call you to jump in there too.

Real quickly, we did keep this to a smaller group today, so I will be sharing the recording more broadly. I just want to make sure I let everybody know that, but I can also send the recording to you all later this week as well. But thank you again so much for being here today, and let's jump in.

I know, Wes and Hadley, I just briefly introduced you, but if you want to say hello here first too and maybe also let us know something you do for fun outside of work. Okay, Hadley, you go first.

Go ahead, let Hadley go first.

Okay. Hi, I'm Hadley. As Rachel said, I'm chief scientist. I make lots of R packages. And outside of work lately, I've been doing crochet.

I was just thinking of buying one of those the other day, those kits.

Yeah, I got onto it from Woobles, which make it super easy to get up and going, and I highly recommend it for a Christmas present. And the fun, cool Woobles connection is that one of the people who started Woobles was actually an ex-data scientist from Google who actually used our tidyverse in a previous life. So I think that was pretty awesome.

That is, I had no idea. All right, Wes.

Yeah, so I'm Wes. Most of the time I live in Nashville, Tennessee. Over the last year at Posit, I've been mostly, I would say, working on Positron, which is a new polyglot data science IDE that's in public beta. Pretty excited about where that's going.

You know, I rejoined Posit about a year ago, but we've been collaborating actively on Arrow and making polyglot data science projects work better, making Python and R play nicely together since, gosh, must be going back to like 2015 or 2016. So coming up right on a decade, so it's been a pretty long collaboration with the open source tools, and it's great to be able to work together on a day-to-day basis in the company.

I guess we released Feather in like 2016?

2016, yeah. And the fun thing outside of work, let's see, I'm big on cooking and cocktails. I know Hadley's also really into making cocktails, maybe more than me, but during the wintertime I enjoy doing like kind of large braises, you know, putting something in the oven to cook for five or six hours, and that makes for a really fun dinner party.

I think you both have a lot of similarities in your hobbies, right? Don't you also both like to do yoga?

That's right, yeah. But we've never done yoga together to my knowledge.

So let me jump in with some of the questions people submitted ahead of time, and we could start early days here. So the first one is, how did you both get into open source? Wes, do you want to go first?

Yeah, for me it was a bit stumbling into it because I started doing Python programming back in like 2007, and I was working inside a hedge fund where all the code was very secret and there was no open source, and even using open source was a little bit dicey. You had to be really careful about what code you pulled in and everything was really scrutinized.

But I learned about the scientific Python community and started looking into these different projects and how they became open source projects and what wasn't an open source project. And at a certain point, this was like the middle of 2009, I decided that I really wanted to open source what was then a very early version of pandas as an open source project.

And so I finally got permission to do that and then I went to my first PyCon in 2010, and that was my first foray in the Python community. And a lot of the folks in the scientific Python community, like NumPy, SciPy, people who go to the SciPy conference, I met them and then they mentored me in how to do open source, how to build open source communities. And it just became a bit of an addiction, I guess, after that, and I really enjoy working in public and building tools that are freely available on the internet and have a lot of impact.

And Hadley, what about you? Why data science for you?

Yeah, so in like high school I really enjoyed both programming and statistics, and so I ended up doing a double major in computer science and statistics, which at the time seemed like a weird combination to a lot of people, but is now obviously what we call data science.

So I did that at the University of Auckland, which was the home of R. So as far as I can tell, I actually started using R in 2003, and I had to look up, and that was R version 1.6, which is a little horrifying to me that I've been using R for like 21 years now. So that was open source, and that just kind of felt natural to me to try and develop R packages and release them in open source, and just like such a great way to have an impact on the world.

And you know, my original career track was more academia, thinking I would be a professor somewhere one day, and it just seemed to me like open source was just such a great way to get your ideas in the world and not just provide like a text description of what you're working on, but to provide code that people could actually use to implement your work.

Okay, let me jump into some of the package-type questions, but I see a few coming into the chat as well, so thank you all for putting questions there too. I noticed a few of the pre-submitted questions focused on pandas and also mentioning Polars. So I'm curious, Wes, how do you envision pandas evolving over the next year in response to performance-first single-machine data frame libraries? That is a mouthful. Let me copy the questions into the chat so you all can see them too.

Yeah, this is a pretty common question. Because pandas has millions of users, it's very hard to make large, sweeping changes to the project. So some years ago, back when we were starting the Arrow project, which provides kind of a more efficient data management layer—so like a place to store data efficiently in memory and then compute all the data frame operations really efficiently against that data—there was a discussion about, could we make large, sweeping changes to pandas to make it a lot faster and more efficient, have better scalability and memory use at the single node?

But ultimately we found that making significant changes would cause too much disruption to people that depend on pandas for all of their business applications. And so over the last 10 years, I haven't been actively involved in day-to-day development in pandas, but it's been really careful to introduce new components, to refine the internals to make them more efficient.

But ultimately the project has to preserve its API and not make changes too quickly because that risks breaking people's code and harming people that don't have tests for their production code.

One of the big changes has been the introduction of a more robust extension arrays system, so that enables people to use Arrow arrays in their pandas data frames so they can get a lot more efficient string data types and get better analytics performance that way. There've been some other performance and memory use optimizations around the project. But in terms of really high-performance computing for data frames, I think that's mostly been happening in the DuckDB and Polars projects.

You can feed a pandas data frame into DuckDB and use DuckDB to execute on it. And I think maybe similarly with Polars, but without the burden of supporting over a decade worth of legacy code and existing API, it's been nice for projects like Polars to be able to rethink the data frame API and build something new from the ground up that's focused on performance and scalability, but also with a much smaller API.

And so the way I describe Polars to people, it's like a much smaller, simpler API. There's no row labels. There's a bunch of stuff that makes things more complicated in pandas that doesn't exist in Polars. So I think Polars is maybe more similar to an R data frame, or if you're using dplyr, the dplyr API and the Polars API are very similar.

So I thought I would be able to quickly find who asked that question and be able to pull you on, but I wasn't able to. So if that was your question and you want to ask any follow-up as well, feel free to jump in here too. So Skylar, I see you had asked a question in the chat and I would love to have you ask that live if you want to jump in.

Yeah, sure. It's buried somewhere in the chat. So I work for the Washington State Department of Health. We have a pretty large user base of R users. We also have quite a few Python users as well as our technical capability continues to expand.

And we've been struggling creating documentation that serves both of those communities. So with the advent of Posit Workbench coming to us soon and with the advent of things like Positron and these polyglot IDEs, some of us use VS Code too, so Positron shouldn't be that big of a leap there. But we've been trying to create documentation that can serve both communities better with Quarto, especially since Quarto works well in Python and R, but we've had challenges using them together.

So we want to use Quarto to share documentation with different contexts, the same documentation, but quickly switching between R and Python for our users that need to see one language or the other. They usually don't know both. It's usually only R or only Python. And I was just curious, are there examples out there or recommendations that you might have for creating this type of documentation that we can switch between quickly?

There's one thing that I'm sure I saw in Quarto, and that's you can use tab sets. And I think if you give the tab sets all the same name, you can kind of switch them globally on a page. So then you can have R code and Python code each in their own tab. And then when you pick one for Python, it changes everywhere.

I can't find that in the Quarto docs, so maybe I imagined it or maybe it's not documented. But I know that was something that came up in some of our internal discussions as we start to create more packages that work with both R and Python as well. So that's definitely something to try with the tab sets if you're not already.

Great, yeah, and I'll take a look. I'm curious about the global switching because that would be perfect. I'm just not sure how to implement that yet, so I'll dig around.

Yeah, and if it doesn't work, just ask because it should work.

Okay. I was just Googling and I found this Quarto extension called tabby, T-A-B-B-Y, that just makes it easier to create code blocks with tab sets so you could, like, switch between the R version of the code block and the Python version of the code block. I'm not endorsing it. I haven't used the package, but it came up in case that's interesting.

I just found it in the docs, so I dropped a link in the chat. It is supported. You have to add a group thing to your tab sets.

Okay, great. These are great recommendations. Thank you.

Thank you. Okay, I see Manuel, you had asked a question when you registered about Positron, and I'm seeing some excitement about Positron in the chat too. And feel free to jump in if you want to add any more context too. But the question was, in what ways does Posit see using the best of both for R and Python development occurring in Positron?

Am I the only Manuel?

Sorry, Manuel, yes. That's you.

Yeah, and I guess I was going to add a different question slightly on this theme, so I'll embellish it if you all will allow me. I'm with ExxonMobil, so I'm with a large enterprise and we have many products, many solutions. One of them is Databricks.

And I get the sense that the individuals very passionate in either community are accustomed to their IDE of choice, right? So it was RStudio or Spyder or whatever, and now maybe Positron. But I'm finding myself having to build solutions that are so large that I'm not certain if that's the right home anymore.

So maybe the question can be, what's the continuing value proposition for something like Positron when the landscape continues to change and the scale of things that people are being asked to build could grow? So I get it if I'm modeling, if I'm deploying something to predict, that IDE experience is very powerful. But for a lot of what I have to do for business intelligence or analytics, they just want a report, so I don't necessarily need that, right? So I kind of wandered. I hope I didn't get us too crazy.

I don't know if you want to take a stab at that, Wes, or I can.

Sure, sure. Well, I don't know how much folks in this call know about Positron, but the idea of Positron was to develop the kind of—you can think of RStudio pioneered what we can think of as the classic four-pane data science layout with the console, the code editor, the variables pane, and the plots pane. And so you can move between—and there's some other components like the connections pane for interacting with databases, the data viewer for being able to look at your data frames and your tabular data. But having each of those concepts as first-class citizens within a development environment is really powerful. And I think RStudio has shown that over the last 15 years with its enduring popularity.

And so the idea with Positron is that we wanted to create that same kind of experience and make it available to Python users, but in a polyglot-first IDE. So it's a kind of a difficult problem to build from the ground up something that works equally well in R and Python and supports all of those different components. So we chose to build Positron on top of the open source VS Code codebase. So we have basically an extensive set of customizations and components that we've built on top of open source VS Code.

And we've created that kind of hybrid IDE where you can, within the IDE, have both an R session and a Python session running. And so you might have one tab that's an R program where you're doing something in R and then another tab that's Python. And whenever you switch contexts, it will change the active session and that will change the variables that are displayed, the plots, and the different components in that four-pane data science layout.

You can imagine this has been an awful lot of engineering, but I think it reflects how we as a business are thinking about building tools going forward, building things polyglot from the ground up, similar ideas with Quarto. And Connect is also being built as a polyglot application and document publishing platform.

So it's going to take a long time before Positron—well, I should qualify, it will take some time before Positron is able to reach the level of polish that RStudio has after 15 years of development. But it's an early stage project. We're really interested in feedback and users. I think it will be available as a preview in Posit Workbench in the near future, maybe in the first quarter of next year. And then we're hoping for it to become generally GA production at the end of next year or early 2026 in terms of timeline.

But we're making a big investment there and supporting not only Python-first teams, but people who are just using Positron for Python. We want them to have a great experience, but also teams that have a lot of R users and Python users, we want them to be able to work effectively within the development environment and switch between the R context and the Python context.

Just to kind of emphasize what Wes said about polyglot, today that means R and Python, but the idea is that we've built this foundation that no matter what the next data science language or environment is, we can build the tooling for that. So you've got that one place that you can be using all of your favorite data science tools regardless of what language or tools you're using.

Thank you. Realizing we have so many questions that we may not get to, but we will figure out some way to keep that conversation going and answer all these questions.

But to deep dive on that a little bit, there was another question: I'm using Python and R for analytics and production. How can Posit Workbench or Connect help us integrate Python scripts and R models into a cohesive and efficient workflow?

I think the goal of both Workbench and Connect is to put R and Python on equal footing. So regardless of whether you're using R or Python, you can develop your scripts in the same editing environment and you can publish them to the same environment using the same tools. So I think that's really about helping both 100% R and 100% Python teams or even individuals work effectively.

And then how do we make sure those teams, the R users and the Python users, can collaborate as effectively as possible? And to me that's mostly happening on the open source side. Like that's making sure on the R side that we have this nanoparquet package so that you can read and write Parquet files, which are a great way of sharing data with your Python colleagues.

That's things like the pins package, which we have for both R and Python, that allows you to save data sets and share them with your colleagues really easily. Tools like vetiver for model monitoring that work in both R and Python, Great Tables that work in both R and Python. So having these tools where you end up with a shared vocabulary and a shared tool set and shared conventions around storing and using data that hopefully ease some of those boundaries a little bit.

Thank you. I was trying to add those links as quickly as I could, but I might need some help from everybody.

Yeah, I see Jeffrey mentioned orbital, which is another really cool tool which basically lets you take your tidymodels workflows and convert them to SQL. And obviously once you've got your model predictions computed in SQL, you can deploy that in any database, which is just such a really cool idea.

Okay, let's take a quick detour to the AI conversation. I see some questions submitted ahead of time on AI and also LLMs. What is Posit's roadmap for LLMs, both for folks developing LLM apps and for developers using Posit products?

I don't know if we're at the point where we have a roadmap, I'd say, but we have a lot of internal skunkworks projects on the go to try and figure out what do LLMs mean for data scientists, both for doing data science, whether that's extracting structured data from unstructured text or writing the code that you use to do data science. So we're exploring a bunch.

Personally, I've been working on the elmer package for R, which makes it easy to use any of a range of LLM providers from R programmatically. That's hopefully going to go to CRAN tomorrow or maybe the day after or maybe Friday, failing that.

And then I think we're really thinking about how should AI, how should LLMs and Positron interact? Like, is there something special for data scientists? Is this just kind of a generic programmer software engineering problem and we can integrate with existing tools like Continue or Codeium or any of the 17 other LLM VS Code extensions that I forget the name of? But no roadmap, but I think a lot of interest, a lot of excitement, and a lot of experiments happening.

Yeah, I mean I think one of the things that we're looking closely at is how—because I assume that a lot of people in the call have used Copilot or have used one of the other LLM VS Code extensions like Continue. I personally recently just switched from using Copilot to Continue.

And so you install the Continue extension. It's kind of like an open source Copilot autocompletion, and it does code editing and chat kind of within, and you plug in your own API key from your preferred model. Like I'm using Anthropic, the Anthropic API. It's very inexpensive to use, but you could also plug in an OpenAI API key.

It uses Mistral for code completion. So Mistral has a code autocompletion model called Codestral. That's, I think, one of the best low-latency autocompleter models that's out there. So I've been learning a lot about that.

But I think one of the things that we're taking a close look at is how we can take a general-purpose LLM AI assistant that's for software engineering and augment the context with information from the data science environment. So that's things like the column names in your data frames and kind of other information that we can cheaply glean about the active data science environment to make the prompts and the suggestions from the AI more contextually helpful based on what you're doing.

And so if the LLM is just looking at the code in your code editor, it may lack the context that can be picked up from looking deeply at the data. And so you can imagine this is a pretty significant engineering problem. And we also want to make sure that we don't bite off more than we can chew and that we're taking advantage of what's out there and not building too much from scratch ourselves.

Josh, I see that was your question. Thank you. Do you have anything you want to ask as a follow-up?

I wish I had something thoughtful to add. My head's kind of along those lines I added in the chat. At this point, most of the LLMs we're using are an API endpoint. Where I work, we've developed an internal FastAPI to hook us into every LLM we need.

So I'm able to develop with LLMs right in R. I'm not stuck using Python for everything. I'd say the one place I'm still stuck being behind in R is vector databases, RAG, network searches, that kind of stuff. So that's still where I'm struggling a little bit to argue to our leadership that it's worth sticking with R when, hell, if you want to do RAG, you have to develop it in Python and use Chroma or FAISS or whatever else.

I will say that's very much on my to-do list for next year, to do a package for RAG in R. What I currently have to show for it is a name and a logo, but hopefully next year there will be some. I'll put the logo in the chat.

One neat thing—I don't know, I haven't built anything with it personally, I've just seen demos, but there is a chat widget in Shiny. So if you have a Shiny dashboard or something that you're building, there are components that could enable you to add an LLM chat sidebar to a dashboard or Shiny application.

And so I think with a little bit of legwork, if you're willing to spend the energy to twiddle with generating prompts from the other metadata in your Shiny dashboard, that could be used to build some pretty interesting things. But I think it's definitely early days in terms of realizing the full implications of all the different things we can do with these tools.

That's where I'm headed as well. I think we can get there. R for Shiny and even RAG, we're moving towards an API endpoint rather than requiring certain hardware. So I'm hoping to build the next iteration, get off of Streamlit, Chainlit, and try something right in Posit Connect next year.

Thank you both. So another question was, are you using AI and if yes, which part of your way of working could benefit most from AI? And Hadley, I'm wondering if this hex image was created with AI now.

Yeah, a lot of my hexes now are created by—I use DALL-E to do a bunch of kind of experimentation to kind of get the sense of what I want and then I work with one of our designers at Posit to kind of finish it off. But I found them really useful for brainstorming hex logos.

More usefully for work, I guess I find them super useful when I'm programming in areas that I'm not that familiar with, like doing web development, some stuff there, just really useful. Like I can kind of read JavaScript if it's been written for me, but writing it is painfully slow. So having someone at least get me 90% of the way there makes a huge improvement to my productivity.

And I could also look at my ChatGPT. I use it for, I don't know, ridiculous stuff. I used it recently: I was in Japan and I asked ChatGPT to create a walking tour of Kyoto that avoided tourist spots and it did a pretty good job. Not coding. What about you, Wes?

Yeah, I think my use of AI is similar to Hadley's. I mentioned that I currently use the Continue VS Code extension and that's relatively recent, and I actually held out on using Copilot for a long time because I felt like, hey, I don't need an AI to help me write code.

But then I found myself working on codebases, and especially like JavaScript and TypeScript codebases, where there's just a lot of concepts and things that I was not familiar with, a lot of library code that I didn't fully understand, as well as like a new programming language.

And so I find that it really helps me with the blank slate problem of starting on something new. In the old days I would spend an hour Googling things and looking up how to do stuff on Stack Overflow, whereas now I can ask it to insert some template code, get me started. Maybe it's not right the first time, but then I can edit it to my satisfaction.

I also find that it's very good at refactoring stuff. So I used to manually refactor code, but the other day I started to refactor some code and as soon as I started doing it, I think the autocompleter just realized what I was doing and made all the right suggestions. And so rather than having to type out the thing I was doing, I just pressed Tab five or six times and it did exactly what I wanted to do, kind of like magic.

So I think there's a certain set of places where it really helps with boilerplate and stuff you could do, but maybe you'd have to do some Googling, and things you're not familiar with. But I found it definitely made me a lot more productive.

And like Hadley, I've also used it for plenty of just general life stuff, like creating new recipes, modifying recipes, help with travel planning. So I also recently went to Japan and we used ChatGPT to do a bunch of travel planning and it was super helpful. So if you haven't tried it for that, I definitely endorse.

I think to me the use cases where it's best is the sort of brainstorming stuff. You never really trust it 100%, but it often gets you like 90% of the way there. And another kind of framing I think of is like all of these things you used to Google and you just kind of blindly trust whatever you get with Google. And if it's a recipe, you've also got to scroll through 15 pages of the person's life story before you actually get to the recipe. ChatGPT is like almost uniformly better for those kind of tasks where actually getting the 100% correct answer is not that important, but you're really just looking for a starting point.

On the recipe one, one of my favorite websites is Just the Recipe. You put in the link and it just cleans it up.

Let's see. Adam, you had asked a question here in the chat a little bit earlier. Do you want to jump in here next?

Yeah, let's get back to a conversation we were having earlier around just sort of the R and Python relationship and interoperability. And the question is mainly around what Emily Riederer calls the ergonomics of the language. I find myself when I work in R, I'm really used to the tidyverse. It has a very natural kind of workflow, the way you wrangle data.

When I go into Python, my brain breaks and I just can no longer think about how to manipulate. I feel so dumb. It's like that meme, “Do you know how smart I am in R?”

There are these community-led initiatives to kind of make Python in some ways feel a bit more like that tidy workflow, right? They're out there. I'm wondering if Posit is investing in ways to sort of unify the language ergonomics so that the switch between the languages is more natural, not just in the IDEs and the tools, but like the language APIs themselves.

I mean, Wes might have another perspective, but I think we are doing this a little bit in terms of packages like gt and Great Tables, like ggplot2 and plotnine, and I think dplyr has influenced Polars a lot.

But I have to say, I find Python packages really strange. And I think the strangest thing, the thing that I find the weirdest and strangest about Python packages is they don't have logos, they don't have hex logos, and they don't have stickers. And I think that's really weird and disturbing. And that's why you should use R, because we have cool stickers.

Well, case closed then, I guess.

It's funny. I never really thought about the logos thing until working more with the R community. And yeah, I think it would be good to have more logos.

On the API front, I know that I started a project called Ibis, which is like a portable data frame API very much inspired by dplyr. Getting on almost a decade ago, there's kind of a growing community of people that have built that and built out different backends. It works really well with DuckDB out of the box, and Polars and pandas. And you can use it with BigQuery and Snowflake and Presto and all these things.

And so I think that's been one area where it's been a little bit under the radar because everybody uses pandas and so they're not thinking as much about, hey, what's the value of a portable data frame API? But there's another project called Narwhals which is similar to Ibis but is using the Polars API as the API interface. So it's similar. I think Narwhals is like the way that dbplyr is related to dplyr in terms of making dplyr expressions run on databases. I think Narwhals is the same concept but for the Polars API.

But I agree that stuff like the Python port of Great Tables helps at least with the data presentation problem, like reducing some of the cognitive dissonance moving between languages. There's plotnine, which is basically a Pythonic port of ggplot2. So if you're looking for something that maps semantically, if you're used to ggplot2 and you want to be able to express things in the same way in Python, you can do that.

But it's because the Python ecosystem is so big and so federated, it's a little bit more of the Wild West, whereas the R ecosystem is more curated and there's more of, at least within stuff in the greater tidy cinematic universe, there's a little more of ideological consistency, of like, we have to make all these libraries work well together. And so that's helped create a cultural cohesion that isn't as present in the Python world because it's so federated, if that makes sense.

But I know it's something we talk about at least and something we're trying to make better, but it's difficult. It's a very big ship that we're trying to steer with a small rudder, so it takes time to make changes. And there's a lot of noise that has to be tuned out, choose to use fewer tools and ignore other stuff. But I can appreciate that it's difficult.

Do you think that language cohesion is a function of R being a smaller language in general, there's fewer players, and as you scale you kind of inevitably have this volume and noise you're talking about?

I think Hadley would probably have a better view, but my outside impression is that it's not just about the language size or the community size, but I think that the developer community is more cohesive and there's more dialogue and collaboration. And so I think there's been more of an active effort where the tidyverse is kind of this gravity well, like it's created almost like a desire within the community to sort of create things that play nicely together, that are cohesive for the benefit of end-to-end productivity. It's like, oh well, you want to build a new thing, well, it needs to work well kind of within this ecosystem of tools to play nice with people that are using these other 15 packages in their daily workflow.

Yeah, I mean, I think the R community is smaller and it feels more centralized. Like another kind of interesting difference is the difference between CRAN and PyPI, where CRAN is such a pain if you're a package developer because you are responsible for making sure your package is compatible with all the other—you're not breaking other packages on CRAN. Whereas with PyPI, it's really easy to deploy a package to PyPI, but now it's the user's responsibility to debug package incompatibilities. And so there's something, I feel like the R community is kind of more centralized by nature, and there's lots of good things about that and there's obviously lots of good things about being more decentralized and spread out like the Python community.

Yeah, thanks so much.

The one thing that I always think about the decentralized version is like when we have a tidyverse dinner or something and we're all walking, I'm like, we probably shouldn't all cross the road at the same time. That could be really bad. The bus factor is definitely not one, but if the bus hits the whole team, it would be pretty bad.

So I see there were a lot of questions about using R and Python together because I think most teams have both R and Python users now. But one was, what is your recommended architecture or approach for creating a blended web-based application?

I have no idea.

So like blended in the sense of one that uses both R and Python?

Yeah, so I'm not sure exactly who asked the question, but I'm imagining there's a team that has both R and Python users and they're working on a project together where the output is some web app that someone's using to make decisions.

Okay, I guess you have to make a decision where the front-end portion of the app is built, like whether you build the application in R, say, using Shiny, or in Python using Shiny, Streamlit, or Dash. They're all supported in Connect, for example, so you can choose your app framework, choose your fighter basically, and then you can publish it.

And then if you need to cross between the languages, from Python you can call R code that's within the application using, I guess, reticulate is the thing that people use, and then from R you can call Python code with reticulate. And so it's a bit of a choice based on where you want to maintain the application portion of things.

Maybe in some ways, or in many ways, building the application layer in R is kind of a lot nicer, especially in the publishing experience if you're working within RStudio. I know, I think we're working to achieve the same level of one-click publishing and making application development work as smoothly for the Python app frameworks and Posit as they do if you're building an application in R and RStudio.

So in time I think they'll be roughly equivalent, but yeah, I think there's maybe some complexity involved with managing your code environment because you have your R package environment and your Python package environment, but I'm not sure what's the state of the art for keeping those synchronized.

Yeah, I see, Darren, you actually had a question on that as a team that uses both R and Python. I think it was something about packages. Do you want to go next?

Yeah, I think Wes kind of addressed that, but even with Posit, they support both R packages and equivalent ported Python packages, and I was curious from an engineering perspective how you're maintaining those and keeping those synchronized or maintaining those in a way where it makes sense to the developers and maintaining them going forward. I guess what are the challenges, and what advice do you have for teams that have internal packages in R that also need to have those in Python?

Hadley, you want to give that one a go?

Not really, but I commented on another thread asking the same question, saying that it would be worthwhile maybe having Edgar and Stretch come and talk to this meeting about that, since they both have experience developing both R and Python packages simultaneously. I think they'd have some good ideas about how you can minimize the amount of copying and pasting you do.

I think that's another place where it seems like LLMs are really useful, or getting increasingly useful, for translating code from one language to another. Certainly not going to be 100% correct, but will it radically speed up translating from one system to another? I suspect so.

Okay, thank you, and I am excited to go through this chat and see all the follow-up actions later as well. But Sam, I see you asked a question earlier. I'm going to re-copy it here. Do you want to ask that next? Sam Tyner-Monroe.

Thanks, hi, yeah, I'm an R user and I manage some people who use Python, and of course with LLMs everybody's using Python more. But for those of you with experience going from R to Python, what are your favorite resources for package documentation, tutorials, other sort of learning materials generally?

And I saw somebody else in the chat too say that Python documentation tends to be quite difficult to learn from and understand compared to R package documentation. But yeah, just wondering what some good resources might be. Thanks.

I see, Hadley, you're unmuted, Wes, you're unmuted. Who wants to go first?

I know that Quarto has been helping a lot. For Python packages, it's called Quartodoc, and a number of Python projects have moved over to building their websites, kind of a hybrid of documentation, blogs, tutorials, where they publish content for their packages, through doing it with Quarto.

And so in terms of if you have projects that are doing documentation both for R stuff and for Python stuff, that definitely helps with having fewer tools to master in terms of authoring and publishing content. But yeah, it is challenging. I mean, there's many different documentation frameworks. I think in Python there's not only Quartodoc, but there's still Sphinx and there's MkDocs and there's a number of other documentation frameworks.

But I think I've been advising most people to move not only their code blogs and anything code-related or Python-related over to Quarto, just because of the benefits of working within a polyglot framework.

Yeah, I think the surprising thing to me is just how—the other thing that Python kind of lacks that R has pretty deeply ingrained is the idea of vignettes. I think Python generally, there's good function and method documentation, but that idea of having these longer-form documents which explain, that's just less baked into the packaging system in Python than it has been in R.

Partly because R always had this very strong academic connection where there's this idea, at least historically, if you're writing an R package you're also going to write a paper about it. So you want somewhere to put that long-form, detailed technical discussion.

I'm getting this nervous energy as we get to the end because we have so many great questions still. But one of the other questions was: frameworks like Polars and DuckDB are making what was big data smaller. Do you see any trends or further innovations in this area?

I mean, I think these projects will continue to get better and attract more add-on third-party library integrations and just become more integrated and useful within the mainstream programming environment, both in Python and R.

Posit has worked with DuckDB Labs on integrating DuckDB with dplyr, and we made similar investments in making dplyr work better—or not dplyr, but DuckDB work better with Python. And so, yeah, I think my hope is that Polars and DuckDB just become more and more popular and widely used and that we don't end up with 10 different projects that are solving similar problems.

But it is true that these tools have really opened up, especially on big machines, big servers with lots of cores and lots of RAM, what you can do on a single machine now is pretty impressive, and there's fewer and fewer cases where you need to spin up a distributed cluster and use Spark.

So having just the ability to work at a single node, or if you're working in the cloud to say, “Oh, well, I'm working on a big problem and I can spin up a large instance to do something with DuckDB,” that's amazing, and to not have to go through the complexity of porting a workflow to use Spark and run something in EMR or whatnot.

Yeah, I think the trend that's really interesting to me is the unbundling of data storage and compute. When you look at MySQL and Postgres, they have a completely different way of storing data on disk. But now, if you have a directory of Parquet files, you can use that with DuckDB, you can use that with Arrow, you can use it with Polars, you can use it with Athena.

And just that idea that you can compute on your data with lots of different engines, I think, is really powerful. And tools like DuckDB and Polars are bringing those to your laptop so that you can be working with gigabytes of data pretty easily. And I think it gives you a much higher speed of iteration than having to work with a tool like Spark, where you have to create a job that could spread over a bunch of computers, aggregated back together and sent to you. So I think a really interesting trend.

Thank you. Libby, I know you had a question. Do you want to go next?

Sure. My question was, who are your data heroes? Because you two are probably aware that you are lots of other people's data heroes or programming heroes. Who are yours?

I don't know about data heroes, but I'd say JJ is definitely one of my programming heroes. I think there's many things that are incredible about JJ, but the thing that I find most incredible is his willingness to move from an area where he is an expert and knows it down pat to a new area where he knows nothing.

And that, I think, is just incredibly brave and an incredible tool, to be able to say, “I'm a master, I've mastered this, and now I'm going to go over here and become a novice again.” I just have a huge amount of admiration for that.

Yeah, I mean, I've become a big fanboy of the DuckDB creators, like Mark and Hannes. And Rachel mentioned that there's a data science hangout on Thursday with Hannes, who's one of the creators of DuckDB.

And in addition to being just super nice people, occasionally a bit sarcastic and with very dry humor, they're really great people and really collaborative. And I've just been impressed with their willingness to take on any problem and say, “Oh, we're unfazed by it. We're going to make DuckDB work on this problem. We're going to make DuckDB do this. We're going to make DuckDB do that.”

And so I think what they've been able to accomplish with a small team, kind of run circles around many startups that have 100 engineers, just goes to show that it isn't about the number of developers working on a project. Small teams of people who are really focused and motivated can really accomplish great things.

And in general, I've been really excited to have just more collaboration with the traditionally pretty crusty, stodgy, non-collaborative database community. It's a pretty insular community with mostly commercial software projects, and so to have not only an open source database project but one that is collaborating with folks like Hadley and me with open arms has been really exciting and, I think, made the future a lot more interesting.

Thank you so much. Okay, so maybe one quick last question. What's something that you both are excited about for the next year ahead?

I will say, building off what Wes said, another project that I think is incredible is Typst, which is this recreation of LaTeX, or everything that LaTeX could do in terms of creating high-quality PDF publications. Like, that's something I just assumed I would never see a replacement for LaTeX in my lifetime because it was just too big and too complex. And the Typst development team, which I think is only a couple of people, just dived into that and produced this system that's incredibly good and incredibly fast, and I think that's so cool.

Yeah, I mean, for me, I think I'm excited about all the stuff that we're building in Posit and getting that into the hands of more users. But on the AI front, I think I'm excited for some of the hype to settle down and for there to be maybe not 10 new AI tools to look at every week.

I think for there to be a little more consolidation, and then for folks like us who are just trying to make people more productive, we can focus on fewer things and just have the goal be to make people more productive. And so as usage of these different tools and however many different LLM models are out there, I think more consolidation and fewer things for us to look to integrate with will be a good thing. So I expect the next 12 months should be good in terms of settling down some of the hype and having more consolidation in the AI space.

Thank you both so much. I really appreciate you taking the time to join us all, Wes and Hadley. I know the hangouts normally go by really quickly, but this hour has been the fastest of all of them. So thank you all so much for all the great questions and taking the time to join us as well.

As a reminder, if you had fun today and want to find out about other Posit events, I'm going to share a link for you to subscribe to find out about those. But also I would love to hear from you and hear what your thoughts were on today's session. I'm going to share a three-question survey with you in the chat just in case it doesn't pop up at the end of the meeting for you.

And if there were questions that we didn't get to that you want to hear more about, we'd love to chat more with you too. But wishing you all a wonderful holiday season and a happy new year. Thank you all.

Thank you.
