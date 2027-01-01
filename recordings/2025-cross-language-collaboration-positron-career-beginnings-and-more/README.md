# Cross-language collaboration, Positron, career beginnings, & more

**Rachel:** I'm so excited to have you here for this special event today. I'm joined by Wes McKinney, entrepreneur and open source software developer focusing on data science tools and analytical computing. Wes is co-creator of the pandas, Apache Arrow, and Ibis projects, and currently principal architect at Posit. I'm also joined by Hadley Wickham, chief scientist at Posit. Hadley builds tools to make data science easier, faster, and more fun. His work includes packages for data science like the tidyverse, which includes ggplot2 and dplyr. Today's session is going to be a casual chat for us all to ask questions and exchange insights about cross-language collaboration.

Wes and Hadley, I briefly introduced you, but if you want to say hello here first, too, and maybe also let us know something you do for fun outside of work.

**Hadley:** Hi, I'm Hadley. As Rachel said, I'm chief scientist. I make lots of R packages. Outside of work lately, I've been doing crochet.

**Rachel:** I was thinking of buying one of those the other day, those kits.

**Hadley:** I got onto it from Woobles, which make it super easy to get up and going, and I highly recommend it for a Christmas present. The fun, cool Woobles connection is that one of the people who started Woobles was an ex-data scientist from Google who used our tidyverse in a previous life. I think that was pretty awesome.

**Rachel:** I had no idea. All right, Wes.

**Wes:** I'm Wes. Most of the time I live in Nashville, Tennessee. Over the last year at Posit, I've been mostly, I would say, working on Positron, which is a new polyglot data science IDE that's in public beta. Pretty excited about where that's going.

I rejoined Posit about a year ago, but we've been collaborating actively on Arrow and making polyglot data science projects work better, making Python and R play nicely together since, gosh, must be going back to 2015 or 2016. Coming up on a decade, so it's been a pretty long collaboration with the open source tools, and it's great to be able to work together on a day-to-day basis in the company.

**Hadley:** I guess we released Feather in 2016?

**Wes:** 2016, yeah. The fun thing outside of work, let's see, I'm big on cooking and cocktails. I know Hadley's also really into making cocktails, maybe more than me, but during the wintertime I enjoy doing large braises, putting something in the oven to cook for five or six hours, and that makes for a really fun dinner party.

**Rachel:** I think you both have a lot of similarities in your hobbies, right? Don't you also both like to do yoga?

**Hadley:** That's right, yeah. But we've never done yoga together to my knowledge.

## Getting into open source and data science

**Rachel:** How did you both get into open source?

**Wes:** For me it was a bit stumbling into it because I started doing Python programming back in 2007, and I was working inside a hedge fund where all the code was very secret and there was no open source, and even using open source was a little bit dicey. You had to be really careful about what code you pulled in and everything was really scrutinized.

But I learned about the scientific Python community and started looking into these different projects and how they became open source projects and what wasn't an open source project. At a certain point, this was the middle of 2009, I decided that I really wanted to open source what was then a very early version of pandas as an open source project.

I finally got permission to do that and then I went to my first PyCon in 2010, and that was my first foray in the Python community. A lot of the folks in the scientific Python community, like NumPy, SciPy, people who go to the SciPy conference, I met them and then they mentored me in how to do open source, how to build open source communities. It became a bit of an addiction, I guess, after that, and I really enjoy working in public and building tools that are freely available on the internet and have a lot of impact.

**Rachel:** Hadley, what about you? Why data science for you?

**Hadley:** In high school I really enjoyed both programming and statistics, and so I ended up doing a double major in computer science and statistics, which at the time seemed like a weird combination to a lot of people, but is now obviously what we call data science.

![Hadley speaks on camera, seated in front of bookshelves.](images/00475.jpg)

I did that at the University of Auckland, which was the home of R. As far as I can tell, I started using R in 2003, and I had to look up, and that was R version 1.6, which is a little horrifying to me that I've been using R for 21 years now. That was open source, and that felt natural to me to try and develop R packages and release them in open source, and just such a great way to have an impact on the world.

My original career track was more academia, thinking I would be a professor somewhere one day, and it seemed to me like open source was such a great way to get your ideas in the world and not just provide a text description of what you're working on, but to provide code that people could use to implement your work.

## Pandas, Polars and data frame performance

**Rachel:** I noticed a few of the pre-submitted questions focused on pandas and also mentioned Polars. I'm curious, Wes, how do you envision pandas evolving over the next year in response to performance-first single-machine data frame libraries?

**Wes:** This is a pretty common question. Because pandas has millions of users, it's very hard to make large, sweeping changes to the project. Some years ago, back when we were starting the Arrow project, which provides a more efficient data management layer—a place to store data efficiently in memory and then compute all the data frame operations efficiently against that data—there was a discussion about, could we make large, sweeping changes to pandas to make it a lot faster and more efficient, have better scalability and memory use at the single node?

But ultimately we found that making significant changes would cause too much disruption to people that depend on pandas for all of their business applications. Over the last 10 years, I haven't been actively involved in day-to-day development in pandas, but it's been careful to introduce new components, to refine the internals to make them more efficient.

![A man in a blue shirt and wired earbuds speaks against a blurred background.](images/00642.jpg)

But ultimately the project has to preserve its API and not make changes too quickly because that risks breaking people's code and harming people that don't have tests for their production code.

One of the big changes has been the introduction of a more robust extension arrays system, so that enables people to use Arrow arrays in their pandas data frames so they can get a lot more efficient string data types and get better analytics performance that way. There've been some other performance and memory use optimizations around the project. But in terms of high-performance computing for data frames, I think that's mostly been happening in the DuckDB and Polars projects.

You can feed a pandas data frame into DuckDB and use DuckDB to execute on it. I think maybe similarly with Polars, but without the burden of supporting over a decade's worth of legacy code and existing API, it's been nice for projects like Polars to be able to rethink the data frame API and build something new from the ground up that's focused on performance and scalability, but also with a much smaller API.

The way I describe Polars to people, it's like a much smaller, simpler API. There's no row labels. There's a bunch of stuff that makes things more complicated in pandas that doesn't exist in Polars. I think Polars is maybe more similar to an R data frame, or if you're using dplyr, the dplyr API and the Polars API are very similar.

## Quarto documentation for R and Python users

**Skylar:** I work for the Washington State Department of Health. We have a pretty large user base of R users. We also have quite a few Python users as our technical capability continues to expand.

![The host appears on camera with a conference poster and meeting table behind her.](images/00769.jpg)

We've been struggling creating documentation that serves both of those communities. With the advent of Posit Workbench coming to us soon and with the advent of things like Positron and these polyglot IDEs, some of us use VS Code too, so Positron shouldn't be that big of a leap there. But we've been trying to create documentation that can serve both communities better with Quarto, especially since Quarto works well in Python and R, but we've had challenges using them together.

We want to use Quarto to share documentation with different contexts, the same documentation, but quickly switching between R and Python for our users that need to see one language or the other. They usually don't know both. It's usually only R or only Python. I was curious, are there examples out there or recommendations that you might have for creating this type of documentation that we can switch between quickly?

**Hadley:** There's one thing that I'm sure I saw in Quarto, and that's you can use tab sets. I think if you give the tab sets all the same name, you can switch them globally on a page. Then you can have R code and Python code each in their own tab. Then when you pick one for Python, it changes everywhere.

I can't find that in the Quarto docs, so maybe I imagined it or maybe it's not documented. But I know that was something that came up in some of our internal discussions as we start to create more packages that work with both R and Python as well. That's definitely something to try with the tab sets if you're not already.

**Skylar:** Great, I'll take a look. I'm curious about the global switching because that would be perfect. I'm not sure how to implement that yet, so I'll dig around.

**Hadley:** If it doesn't work, just ask because it should work.

**Interviewer:** I was Googling and I found this Quarto extension called tabby, T-A-B-B-Y, that makes it easier to create code blocks with tab sets so you could switch between the R version of the code block and the Python version of the code block. I'm not endorsing it. I haven't used the package, but it came up in case that's interesting.

**Hadley:** I found it in the docs, so I dropped a link in the chat. It is supported. You have to add a group thing to your tab sets.

## Positron and polyglot data science workflows

**Rachel:** In what ways does Posit see using the best of both for R and Python development occurring in Positron?

**Manuel:** I'm with ExxonMobil, so I'm with a large enterprise and we have many products, many solutions. One of them is Databricks.

![The host smiles on camera in front of the same conference poster and meeting table.](images/00991.jpg)

I get the sense that the individuals very passionate in either community are accustomed to their IDE of choice. It was RStudio or Spyder or whatever, and now maybe Positron. But I'm finding myself having to build solutions that are so large that I'm not certain if that's the right home anymore.

Maybe the question can be, what's the continuing value proposition for something like Positron when the landscape continues to change and the scale of things that people are being asked to build could grow? I get it if I'm modeling, if I'm deploying something to predict, that IDE experience is very powerful. But for a lot of what I have to do for business intelligence or analytics, they just want a report, so I don't necessarily need that. I kind of wandered. I hope I didn't get us too crazy.

**Wes:** Sure. I don't know how much folks in this call know about Positron, but RStudio pioneered what we can think of as the classic four-pane data science layout with the console, the code editor, the variables pane, and the plots pane. And there's some other components like the connections pane for interacting with databases, the data viewer for being able to look at your data frames and your tabular data. But having each of those concepts as first-class citizens within a development environment is really powerful. I think RStudio has shown that over the last 15 years with its enduring popularity.

The idea with Positron is that we wanted to create that same kind of experience and make it available to Python users, but in a polyglot-first IDE. It's a difficult problem to build from the ground up something that works equally well in R and Python and supports all of those different components. We chose to build Positron on top of the open source VS Code codebase. We have an extensive set of customizations and components that we've built on top of open source VS Code.

We've created that kind of hybrid IDE where you can, within the IDE, have both an R session and a Python session running. You might have one tab that's an R program where you're doing something in R and then another tab that's Python. Whenever you switch contexts, it will change the active session and that will change the variables that are displayed, the plots, and the different components in that four-pane data science layout.

You can imagine this has been an awful lot of engineering, but I think it reflects how we as a business are thinking about building tools going forward, building things polyglot from the ground up, similar ideas with Quarto. Connect is also being built as a polyglot application and document publishing platform.

It will take some time before Positron is able to reach the level of polish that RStudio has after 15 years of development. But it's an early stage project. We're really interested in feedback and users. I think it will be available as a preview in Posit Workbench in the near future, maybe in the first quarter of next year. Then we're hoping for it to become generally available for production at the end of next year or early 2026 in terms of timeline.

But we're making a big investment there and supporting not only Python-first teams, but people who are using Positron for Python. We want them to have a great experience, but also teams that have a lot of R users and Python users, we want them to be able to work effectively within the development environment and switch between the R context and the Python context.

**Hadley:** To emphasize what Wes said about polyglot, today that means R and Python, but the idea is that we've built this foundation that no matter what the next data science language or environment is, we can build the tooling for that. You've got that one place that you can be using all of your favorite data science tools regardless of what language or tools you're using.

**Rachel:** I'm using Python and R for analytics and production. How can Posit Workbench or Connect help us integrate Python scripts and R models into a cohesive and efficient workflow?

**Hadley:** I think the goal of both Workbench and Connect is to put R and Python on equal footing. Regardless of whether you're using R or Python, you can develop your scripts in the same editing environment and you can publish them to the same environment using the same tools. I think that's about helping both 100% R and 100% Python teams or even individuals work effectively.

And then how do we make sure those teams, the R users and the Python users, can collaborate as effectively as possible? To me that's mostly happening on the open source side. That's making sure on the R side that we have this nanoparquet package so that you can read and write Parquet files, which are a great way of sharing data with your Python colleagues.

That's things like the pins package, which we have for both R and Python, that allows you to save datasets and share them with your colleagues easily. Tools like vetiver for model monitoring that work in both R and Python, Great Tables that work in both R and Python. Having these tools where you end up with a shared vocabulary and a shared tool set and shared conventions around storing and using data that hopefully ease some of those boundaries.

**Rachel:** Thank you. I was trying to add those links as quickly as I could, but I might need some help from everybody.

**Hadley:** I see Jeffrey mentioned orbital, which is another cool tool which lets you take your tidymodels workflows and convert them to SQL. Once you've got your model predictions computed in SQL, you can deploy that in any database, which is such a cool idea.

## LLMs in data science and Posit products

**Rachel:** What is Posit's roadmap for LLMs, both for folks developing LLM apps and for developers using Posit products?

**Hadley:** I don't know if we're at the point where we have a roadmap, I'd say, but we have a lot of internal skunkworks projects on the go to try and figure out what LLMs mean for data scientists, both for doing data science, whether that's extracting structured data from unstructured text or writing the code that you use to do data science. We're exploring a bunch.

Personally, I've been working on the elmer package for R, which makes it easy to use any of a range of LLM providers from R programmatically. That's hopefully going to go to CRAN tomorrow or maybe the day after or maybe Friday, failing that.

Then I think we're thinking about how should AI, how should LLMs and Positron interact? Is there something special for data scientists? Is this a generic programmer software engineering problem and we can integrate with existing tools like Continue or Codeium or any of the 17 other LLM VS Code extensions that I forget the name of? But no roadmap, but I think a lot of interest, a lot of excitement, and a lot of experiments happening.

**Interviewer:** I think one of the things that we're looking closely at is how—because I assume that a lot of people in the call have used Copilot or have used one of the other LLM VS Code extensions like Continue. I personally recently switched from using Copilot to Continue.

You install the Continue extension. It's like an open source Copilot autocompletion, and it does code editing and chat within, and you plug in your own API key from your preferred model. I'm using Anthropic, the Anthropic API. It's very inexpensive to use, but you could also plug in an OpenAI API key.

It uses Mistral for code completion. Mistral has a code autocompletion model called Codestral. That's, I think, one of the best low-latency autocompleter models that's out there. I've been learning a lot about that.

But I think one of the things that we're taking a close look at is how we can take a general-purpose LLM AI assistant that's for software engineering and augment the context with information from the data science environment. That's things like the column names in your data frames and other information that we can cheaply glean about the active data science environment to make the prompts and the suggestions from the AI more contextually helpful based on what you're doing.

If the LLM is just looking at the code in your code editor, it may lack the context that can be picked up from looking deeply at the data. You can imagine this is a pretty significant engineering problem. We also want to make sure that we don't bite off more than we can chew and that we're taking advantage of what's out there and not building too much from scratch ourselves.

**Josh:** I wish I had something thoughtful to add. My head's along those lines I added in the chat. At this point, most of the LLMs we're using are an API endpoint. Where I work, we've developed an internal FastAPI to hook us into every LLM we need.

I'm able to develop with LLMs right in R. I'm not stuck using Python for everything. I'd say the one place I'm still stuck being behind in R is vector databases, RAG, network searches, that kind of stuff. That's still where I'm struggling to argue to our leadership that it's worth sticking with R when, hell, if you want to do RAG, you have to develop it in Python and use Chroma or FAISS or whatever else.

**Hadley:** I will say that's very much on my to-do list for next year, to do a package for RAG in R. What I currently have to show for it is a name and a logo, but hopefully next year there will be some. I'll put the logo in the chat.

![The speaker appears on camera in front of bookshelves; the proposed logo is not shown.](images/01808.jpg)

**Interviewer:** One neat thing—I don't know, I haven't built anything with it personally, I've just seen demos, but there is a chat widget in Shiny. If you have a Shiny dashboard or something that you're building, there are components that could enable you to add an LLM chat sidebar to a dashboard or Shiny application.

I think with a little bit of legwork, if you're willing to spend the energy to twiddle with generating prompts from the other metadata in your Shiny dashboard, that could be used to build some pretty interesting things. But I think it's definitely early days in terms of realizing the full implications of all the different things we can do with these tools.

That's where I'm headed as well. I think we can get there. R for Shiny and even RAG, we're moving towards an API endpoint rather than requiring certain hardware. I'm hoping to build the next iteration, get off of Streamlit, Chainlit, and try something right in Posit Connect next year.

## Using AI for coding and brainstorming

**Rachel:** Are you using AI and, if yes, which part of your way of working could benefit most from AI? Hadley, I'm wondering if this hex image was created with AI now.

**Hadley:** Yeah, a lot of my hexes now are created using DALL-E. I use it to do a bunch of experimentation to get the sense of what I want, and then I work with one of our designers at Posit to finish it off. But I found them really useful for brainstorming hex logos.

![Hadley appears on camera; no logo design is displayed.](images/01921.jpg)

More usefully for work, I guess I find them super useful when I'm programming in areas that I'm not that familiar with, like doing web development, some stuff there, really useful. I can read JavaScript if it's been written for me, but writing it is painfully slow. Having someone at least get me 90% of the way there makes a huge improvement to my productivity.

I could also look at my ChatGPT. I use it for, I don't know, ridiculous stuff. I used it recently: I was in Japan and I asked ChatGPT to create a walking tour of Kyoto that avoided tourist spots, and it did a pretty good job. Not coding. What about you, Wes?

**Wes:** Yeah, I think my use of AI is similar to Hadley's. I mentioned that I currently use the Continue VS Code extension, and that's relatively recent. I held out on using Copilot for a long time because I felt like, hey, I don't need an AI to help me write code.

But then I found myself working on codebases, especially JavaScript and TypeScript codebases, where there's a lot of concepts and things that I was not familiar with, a lot of library code that I didn't fully understand, as well as a new programming language.

I find that it really helps me with the blank slate problem of starting on something new. In the old days I would spend an hour Googling things and looking up how to do stuff on Stack Overflow, whereas now I can ask it to insert some template code, get me started. Maybe it's not right the first time, but then I can edit it to my satisfaction.

I also find that it's very good at refactoring stuff. I used to manually refactor code, but the other day I started to refactor some code and as soon as I started doing it, I think the autocompleter realized what I was doing and made all the right suggestions. Rather than having to type out the thing I was doing, I pressed Tab five or six times and it did exactly what I wanted to do, kind of like magic.

I think there's a certain set of places where it really helps with boilerplate and stuff you could do, but maybe you'd have to do some Googling, and things you're not familiar with. But I found it definitely made me a lot more productive.

Like Hadley, I've also used it for plenty of general life stuff, like creating new recipes, modifying recipes, help with travel planning. I also recently went to Japan and we used ChatGPT to do a bunch of travel planning and it was super helpful. If you haven't tried it for that, I definitely endorse.

**Hadley:** I think to me the use cases where it's best is the brainstorming stuff. You never really trust it 100%, but it often gets you 90% of the way there. Another framing I think of is all of these things you used to Google and you blindly trust whatever you get with Google. If it's a recipe, you've also got to scroll through 15 pages of the person's life story before you get to the recipe. ChatGPT is almost uniformly better for those kinds of tasks where getting the 100% correct answer is not that important, but you're looking for a starting point.

**Interviewer:** On the recipe one, one of my favorite websites is Just the Recipe. You put in the link and it cleans it up.

## R and Python language ergonomics

**Adam:** Yeah, let's get back to a conversation we were having earlier around the R and Python relationship and interoperability. The question is mainly around what Emily Riederer calls the ergonomics of the language. I find myself, when I work in R, I'm really used to the tidyverse. It has a very natural kind of workflow, the way you wrangle data.

When I go into Python, my brain breaks and I can no longer think about how to manipulate. I feel so dumb. It's like that meme, “Do you know how smart I am in R?”

There are these community-led initiatives to make Python in some ways feel a bit more like that tidy workflow, right? They're out there. I'm wondering if Posit is investing in ways to unify the language ergonomics so that the switch between the languages is more natural, not just in the IDEs and the tools, but the language APIs themselves.

**Hadley:** Wes might have another perspective, but I think we are doing this a little bit in terms of packages like gt and Great Tables, like ggplot2 and plotnine, and I think dplyr has influenced Polars a lot.

But I have to say, I find Python packages really strange. I think the strangest thing, the thing that I find the weirdest and strangest about Python packages, is they don't have logos, they don't have hex logos, and they don't have stickers. I think that's really weird and disturbing. That's why you should use R, because we have cool stickers.

**Rachel:** Case closed then, I guess.

![A man wearing glasses and a headset smiles at the camera.](images/02309.jpg)

**Wes:** It's funny. I never really thought about the logos thing until working more with the R community. I think it would be good to have more logos.

On the API front, I know that I started a project called Ibis, which is a portable data frame API very much inspired by dplyr. Getting on almost a decade ago, there's a growing community of people that have built that and built out different backends. It works really well with DuckDB out of the box, and Polars and pandas. You can use it with BigQuery and Snowflake and Presto and all these things.

I think that's been one area where it's been a little bit under the radar because everybody uses pandas and so they're not thinking as much about, hey, what's the value of a portable data frame API? But there's another project called Narwhals which is similar to Ibis but is using the Polars API as the API interface. It's similar. I think Narwhals is like the way that dbplyr is related to dplyr in terms of making dplyr expressions run on databases. I think Narwhals is the same concept but for the Polars API.

But I agree that stuff like the Python port of Great Tables helps at least with the data presentation problem, like reducing some of the cognitive dissonance moving between languages. There's plotnine, which is a Pythonic port of ggplot2. If you're looking for something that maps semantically, if you're used to ggplot2 and you want to be able to express things in the same way in Python, you can do that.

But it's because the Python ecosystem is so big and so federated, it's a little bit more of the Wild West, whereas the R ecosystem is more curated and there's more of, at least within stuff in the greater tidy cinematic universe, ideological consistency, of like, we have to make all these libraries work well together. That's helped create a cultural cohesion that isn't as present in the Python world because it's so federated, if that makes sense.

But I know it's something we talk about at least and something we're trying to make better, but it's difficult. It's a very big ship that we're trying to steer with a small rudder, so it takes time to make changes. There's a lot of noise that has to be tuned out, choose to use fewer tools and ignore other stuff. But I can appreciate that it's difficult.

**Interviewer:** Do you think that language cohesion is a function of R being a smaller language in general, there's fewer players, and as you scale you inevitably have this volume and noise you're talking about?

**Wes:** I think Hadley would probably have a better view, but my outside impression is that it's not just about the language size or the community size, but I think that the developer community is more cohesive and there's more dialogue and collaboration. I think there's been more of an active effort where the tidyverse is this gravity well, like it's created almost a desire within the community to create things that play nicely together, that are cohesive for the benefit of end-to-end productivity. It's like, oh well, you want to build a new thing, well, it needs to work well within this ecosystem of tools to play nice with people that are using these other 15 packages in their daily workflow.

**Hadley:** I think the R community is smaller and it feels more centralized. Like another interesting difference is the difference between CRAN and PyPI, where CRAN is such a pain if you're a package developer because you are responsible for making sure you're not breaking other packages on CRAN. Whereas with PyPI, it's really easy to deploy a package to PyPI, but now it's the user's responsibility to debug package incompatibilities. I feel like the R community is more centralized by nature, and there's lots of good things about that and there's obviously lots of good things about being more decentralized and spread out like the Python community.

**Hadley:** The one thing that I always think about the decentralized version is like when we have a tidyverse dinner or something and we're all walking, I'm like, we probably shouldn't all cross the road at the same time. That could be really bad. The bus factor is definitely not one, but if the bus hits the whole team, it would be pretty bad.

## Building blended web apps and maintaining packages

**Rachel:** I see there were a lot of questions about using R and Python together because I think most teams have both R and Python users now. But one was, what is your recommended architecture or approach for creating a blended web-based application?

**Hadley:** I have no idea.

**Wes:** Like blended in the sense of one that uses both R and Python?

**Rachel:** I'm imagining there's a team that has both R and Python users and they're working on a project together where the output is some web app that someone's using to make decisions.

![A woman speaks on camera with a poster behind her describing a “polyglot community.”](images/02683.jpg)

**Wes:** I guess you have to make a decision where the front-end portion of the app is built, like whether you build the application in R, say, using Shiny, or in Python using Shiny, Streamlit, or Dash. They're all supported in Connect, for example, so you can choose your app framework, choose your fighter, and then you can publish it.

## Q&A

**Wes:** If you need to cross between the languages, from Python you can call R code that's within the application using, I guess, reticulate is the thing that people use, and then from R you can call Python code with reticulate. It's a bit of a choice based on where you want to maintain the application portion of things.

Maybe in many ways, building the application layer in R is a lot nicer, especially in the publishing experience if you're working within RStudio. I think we're working to achieve the same level of one-click publishing and making application development work as smoothly for the Python app frameworks and Posit as they do if you're building an application in R and RStudio.

In time I think they'll be roughly equivalent, but I think there's maybe some complexity involved with managing your code environment because you have your R package environment and your Python package environment, but I'm not sure what's the state of the art for keeping those synchronized.

**Darren:** Yeah, I think Wes addressed that, but even with Posit, they support both R packages and equivalent ported Python packages, and I was curious from an engineering perspective how you're maintaining those and keeping those synchronized or maintaining those in a way where it makes sense to the developers and maintaining them going forward. I guess what are the challenges, and what advice do you have for teams that have internal packages in R that also need to have those in Python?

**Hadley:** I commented on another thread asking the same question, saying that it would be worthwhile maybe having Edgar and Stretch come and talk to this meeting about that, since they both have experience developing both R and Python packages simultaneously. I think they'd have some good ideas about how you can minimize the amount of copying and pasting you do.

I think that's another place where it seems like LLMs are useful, or getting increasingly useful, for translating code from one language to another. Certainly not going to be 100% correct, but will it radically speed up translating from one system to another? I suspect so.

## Python documentation and learning resources

**Sam Tyner-Monroe:** Thanks, hi, I'm an R user and I manage some people who use Python, and of course with LLMs everybody's using Python more. But for those of you with experience going from R to Python, what are your favorite resources for package documentation, tutorials, other learning materials generally?

![A woman appears on camera in a meeting room. Behind her is a Posit conference poster reading “A polyglot community of innovators & transformers.”](images/02907.jpg)

I saw somebody else in the chat say that Python documentation tends to be quite difficult to learn from and understand compared to R package documentation. But wondering what some good resources might be. Thanks.

**Wes:** I know that Quarto has been helping a lot. For Python packages, it's called Quartodoc, and a number of Python projects have moved over to building their websites, a hybrid of documentation, blogs, tutorials, where they publish content for their packages, through doing it with Quarto.

In terms of if you have projects that are doing documentation both for R stuff and for Python stuff, that definitely helps with having fewer tools to master in terms of authoring and publishing content. But it is challenging. There are many different documentation frameworks. I think in Python there's not only Quartodoc, but there's still Sphinx and there's MkDocs and there's a number of other documentation frameworks.

But I think I've been advising most people to move not only their code blogs and anything code-related or Python-related over to Quarto, because of the benefits of working within a polyglot framework.

**Hadley:** I think the other thing that Python lacks that R has pretty deeply ingrained is the idea of vignettes. I think in Python generally, there's good function and method documentation, but that idea of having these longer-form documents which explain, that's less baked into the packaging system in Python than it has been in R.

Partly because R always had this very strong academic connection where there's this idea, at least historically, if you're writing an R package you're also going to write a paper about it. So you want somewhere to put that long-form, detailed technical discussion.

## Making big data smaller with DuckDB and Polars

**Rachel:** Frameworks like Polars and DuckDB are making what was big data smaller. Do you see any trends or further innovations in this area?

**Wes:** I think these projects will continue to get better and attract more add-on third-party library integrations and become more integrated and useful within the mainstream programming environment, both in Python and R.

Posit has worked with DuckDB Labs on integrating DuckDB with dplyr, and we made similar investments in making dplyr work better—or not dplyr, but DuckDB work better with Python. I think my hope is that Polars and DuckDB become more and more popular and widely used and that we don't end up with 10 different projects that are solving similar problems.

But it is true that these tools have opened up what you can do on a single machine. Especially on big machines, big servers with lots of cores and lots of RAM, what you can do now is pretty impressive, and there are fewer and fewer cases where you need to spin up a distributed cluster and use Spark.

Having the ability to work at a single node, or if you're working in the cloud to say, “Oh, well, I'm working on a big problem and I can spin up a large instance to do something with DuckDB,” that's amazing, and to not have to go through the complexity of porting a workflow to use Spark and run something in EMR or whatnot.

**Hadley:** I think the trend that's interesting to me is the unbundling of data storage and compute. When you look at MySQL and Postgres, they have a completely different way of storing data on disk. But now, if you have a directory of Parquet files, you can use that with DuckDB, you can use that with Arrow, you can use it with Polars, you can use it with Athena.

That idea that you can compute on your data with lots of different engines, I think, is powerful. Tools like DuckDB and Polars are bringing those to your laptop so that you can be working with gigabytes of data pretty easily. I think it gives you a much higher speed of iteration than having to work with a tool like Spark, where you have to create a job that could spread over a bunch of computers, aggregated back together and sent to you. I think a really interesting trend.

![A man wearing earbuds speaks from a room with bookshelves behind him; no data or slides are shown.](images/03278.jpg)

## Data heroes and projects to watch

**Libby:** Sure. My question was, who are your data heroes? Because you two are probably aware that you are lots of other people's data heroes or programming heroes. Who are yours?

![Libby appears on camera wearing pink glasses and earbuds, with a microphone beside her.](images/03308.jpg)

**Hadley:** I don't know about data heroes, but I'd say JJ is definitely one of my programming heroes. I think there's many things that are incredible about JJ, but the thing that I find most incredible is his willingness to move from an area where he is an expert and knows it down pat to a new area where he knows nothing.

That, I think, is incredibly brave and an incredible tool, to be able to say, “I'm a master, I've mastered this, and now I'm going to go over here and become a novice again.” I have a huge amount of admiration for that.

**Wes:** I've become a big fanboy of the DuckDB creators, like Mark and Hannes. Rachel mentioned that there's a data science hangout on Thursday with Hannes, who's one of the creators of DuckDB.

In addition to being super nice people, occasionally a bit sarcastic and with very dry humor, they're great people and really collaborative. I've been impressed with their willingness to take on any problem and say, “Oh, we're unfazed by it. We're going to make DuckDB work on this problem. We're going to make DuckDB do this. We're going to make DuckDB do that.”

I think what they've been able to accomplish with a small team, running circles around many startups that have 100 engineers, goes to show that it isn't about the number of developers working on a project. Small teams of people who are focused and motivated can accomplish great things.

In general, I've been excited to have more collaboration with the traditionally pretty crusty, stodgy, non-collaborative database community. It's a pretty insular community with mostly commercial software projects, and to have not only an open source database project but one that is collaborating with folks like Hadley and me with open arms has been exciting and, I think, made the future a lot more interesting.

**Rachel:** What's something that you both are excited about for the next year ahead?

**Hadley:** I will say, building off what Wes said, another project that I think is incredible is Typst, which is this recreation of LaTeX, or everything that LaTeX could do in terms of creating high-quality PDF publications. That's something I assumed I would never see a replacement for LaTeX in my lifetime because it was too big and too complex. The Typst development team, which I think is only a couple of people, dived into that and produced this system that's incredibly good and incredibly fast, and I think that's so cool.

**Wes:** For me, I think I'm excited about all the stuff that we're building in Posit and getting that into the hands of more users. But on the AI front, I think I'm excited for some of the hype to settle down and for there to be maybe not 10 new AI tools to look at every week.

I think for there to be a little more consolidation, and then for folks like us who are trying to make people more productive, we can focus on fewer things and have the goal be to make people more productive. As usage of these different tools and however many different LLM models are out there, I think more consolidation and fewer things for us to look to integrate with will be a good thing. I expect the next 12 months should be good in terms of settling down some of the hype and having more consolidation in the AI space.

**Rachel:** Thank you both so much. I really appreciate you taking the time to join us all, Wes and Hadley. I know the hangouts normally go by really quickly, but this hour has been the fastest of all of them. Thank you all so much for all the great questions and taking the time to join us as well.

As a reminder, if you had fun today and want to find out about other Posit events, I'm going to share a link for you to subscribe to find out about those. But also I would love to hear from you and hear what your thoughts were on today's session. I'm going to share a three-question survey with you in the chat in case it doesn't pop up at the end of the meeting for you.

If there were questions that we didn't get to that you want to hear more about, we'd love to chat more with you too. Wishing you all a wonderful holiday season and a happy new year. Thank you all.

**Hadley:** Thank you.
