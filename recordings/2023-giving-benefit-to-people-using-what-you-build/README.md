# Giving benefit to people using what you build

**Rachel:** I am so excited to be joined by my co-host today for the Data Science Hangout, Hadley Wickham. Hadley is chief scientist at Posit and builds tools to make data science easier, faster, and more fun. You might know Hadley's work on packages like the tidyverse, including ggplot2 and dplyr. Hadley, I'd love to have you introduce yourself. Maybe tell us something you like to do outside of work, too, and a little bit about what it means to be chief scientist here at Posit.

**Hadley:** Sure thing. Thanks for having me, Rachel, for finally inviting me. It's starting to get a little hurtful, but glad I could finally make it.

## Making a highly indexed cocktail book

**Hadley:** Outside of work, I'd say I have a dog. It's Lola. She's a 13-year-old Shar-Pei, and that's pretty much what she does these days: sleep. I write books. This is one of my books that I wrote recently, the cocktail book, because I'm also into cocktails.

Because I'm me, all the data for the cocktails is stored in a YAML file, and then it uses Quarto to turn it into a book. I'll show you. It has a table of contents. The primary organization of the book is by spirit, but because I'm extra, it also has one index that lists all of the primary ingredients in the cocktails, so if you want to find something to use orange liqueur.

![Hadley holds the book open to a contents page listing sections by spirit, with page numbers alongside.](images/00222.jpg)

And then finally, it has an index by name, so if you remember the name of the cocktail and want to find it. These were fixing the things that annoy me about cocktail books, that you can never find the cocktail that you're looking for because they're ordered in some arbitrary thing and the indices are so bad. Thanks to the power of Quarto and LaTeX and MakeIndex, it was easy to make a super highly indexed book with a few R scripts.

**Rachel:** I have to ask you, what's your favorite from that book?

**Hadley:** The cocktails I'm enjoying the most at the moment are not in that book because I only discovered them recently, and I can't remember what it's called, but it's an equal parts cocktail: there's rum, falernum, yellow Chartreuse, and lime juice. And Rum Fire is this kind of crazy overproof Jamaican rum.

## Being Chief Scientist at Posit

**Rachel:** Sounds great. I see there's a lot of fans here in the chat. But Hadley, would love to have you share with everybody here, what does it mean to be Chief Scientist at Posit? What do you do on a daily basis?

**Hadley:** Good question. These days I manage a team, the tidyverse team, who's responsible for not only the tidyverse packages, but also many of the packages in the package development ecosystem, so testthat and devtools, usethis and roxygen, and then also some lower-level packages that underpin these things, which often live in the r-lib GitHub organization.

But management is not my passion. I would say I do okay, but it's not what I enjoy and it's not where I want to spend my time. I try and still spend as much time as I possibly can writing both code and books.

I recently realized I felt like I hadn't been getting that much done, and I recognized that felt like it was probably mostly in my head, but then I realized the key reason I felt that way is I wasn't working on a book project. When I am working on a book, I always get up and that's the first thing I do for the first hour or two in the morning. Now I seem to be addicted to writing books, so that when I'm not writing a book, I feel weird and uncomfortable. Now that I've started work on the next book, which is going to be called something like *Tidy Design Principles*, things are feeling much better.

I do some management, I like writing books, and then obviously writing R code. Recently the packages I've been working on are not tidyverse packages, but I've been diving in around Posit, various open-source packages, and seeing where I can pitch in and help out. About a year ago, I guess, or longer, I helped out on the pins package, and then more recently I've been working on the rsconnect package, which helps you deploy your apps to Connect, and the renv package, which helps you create reproducible environments for your R code.

**Rachel:** If anybody ever feels like you're not doing enough, write a book, right?

**Hadley:** I will say my advice for writing a book is that it's easy—or it's simple, I should say—you just have to write for an hour every day for a year, and at the end of it you have a book. And as far as I know, no one has ever successfully followed that advice, so not very good advice.

## Keeping tidyverse packages consistent

**Mike Smith:** Thanks. I don't know if you can answer it directly, Hadley, but if you can give us a feel for it. The tidyverse is huge. It's a massive number of packages, massive number of developers. How does Posit herd the cats in making sure that all of these different development pieces come together and work together effectively?

![A woman wearing wired earbuds speaks to the camera.](images/00512.jpg)

**Hadley:** I would say most of that is we talk a lot amongst the team, and we talk pretty frequently about, when we're designing APIs, why do we favor this design over that design? If we've got something that's important or complex, that's something we'll talk over in a team meeting.

Having multiple people think about these problems, I think, is the key, because it really is past the point where any one person can keep it all in their head. And it's very easy to accidentally introduce inconsistencies because you've forgotten how some function you wrote 10 years ago works. We're a pretty close-knit team that works closely together; that's really important.

The other thing which I'm working on, which I can pop a link to in the chat, is this book called *Tidy Design Principles*, which is where I'm trying to write up some of these principles. It's useful for us because we encode them in writing and we can look them up, but it's also hopefully useful for the community, so you can both see the patterns we follow and get more of a glimpse into how we think about these things. The goal is to have both these are things you should do, but also this is what we were thinking when we designed this interface.

These are the things, these are the trade-offs we considered, these are all of the options we considered, this is why we rejected this one or preferred this one. And then, looking back now, did we regret those choices? Would we have made different choices if we knew then what we knew now?

**Mike:** Talking is definitely the A1 tip. But I can imagine from a project management perspective, it must be difficult to ensure that all of these things—because they're like Lego pieces. You want them to clip together, right?

![The host appears on camera as she asks Mike whether he has another question.](images/00660.jpg)

**Hadley:** Yeah, it's definitely something we spend a lot of time thinking about.

## The gap filled by Tidy Design Principles

**Andy:** Hadley, I saw you, I think, post on LinkedIn the other day or somewhere about the upcoming book. Is there a difference between the design principles and, say, the R Cookbook or R Recipes, or is it an extension of those?

![The host is on camera as she turns to a question about the books.](images/00693.jpg)

**Hadley:** I don't know, I've written a lot of books about R now, but I would say, I think of *R for Data Science* as if you want to learn how to do data science in R. *Advanced R* is if you want to learn how R works as a programming language. And there's this gap in between them.

How do you go from someone being a data scientist who's analyzing individual datasets to someone who's starting to design bigger pieces of code, like functions that you can use in multiple analyses? Or maybe eventually you collect enough of those functions, you want to do a package. When you're writing a function, what do you think about? How do you pick the arguments? How do you name the arguments? How do you choose how they should interact?

This is a book that you've got to be fairly far along in your journey with R and data science, because now you're wanting to write bigger functions. But I think this is a gap in the current selection of R books, which compared to other programming languages have far fewer books on general programming topics like design.

## Making data science in Python easier

**Rachel:** Have you learned anything particularly noteworthy about the Python community and/or space since Posit's rebranding?

**Hadley:** Yes. I don't know how to put this without seeming mean, but it feels like the Python data science space is so hard to do data science in Python. There's so many things that are annoying, from the environment management problem to doing things that I feel like they should be simple in pandas. I don't know, I continue to be amazed that people are as productive as they are in Python with the tools they have on hand.

I think one of the things I'm excited about as Posit starts to contribute to this space is how can we bring our magic of “it just works” into this space so that people can do data science in Python without having to worry about all of these extraneous things that aren't that interesting to data scientists.

## Handling credentials securely in R packages

**Smita:** When you design packages, how do you factor in security given the increasing number of hacking and other attacks that are happening in the enterprise space these days? Thank you.

![A woman wearing wired earbuds appears on camera, seated between two windows with blinds.](images/00890.jpg)

**Hadley:** Security is a difficult one because I think in most of the tidyverse it doesn't really apply. You don't have to worry about security in ggplot2, for example. We think about it more in the packages that require authentication. Typically, when you're getting data, whether that's from an API or a database, you're going to need to store those credentials somehow.

One of the things I've been thinking about in particular recently as I've been working more on using our pro products is how do you make sure those credentials travel both seamlessly and securely from wherever you're doing the analysis to wherever you're deploying the analysis? Currently I think we're at the stage where it's a lot around, how do we help our users learn the right conventions? You should never be typing your password into the console because if you do that, it's easy for it to end up saved in your `.Rhistory` file and it's easy to accidentally commit that to Git, and now you've shared your password with a much wider range of people than you should be.

![Hadley appears on camera in front of a bookcase filled with books, photos, and ornaments.](images/00969.jpg)

## Q&A

**Hadley:** At the moment, I think there's a lot of use of environment variables, which are a little bit safer, at least because you're not storing them literally in your code. But how can we do better at providing tools for saving those securely and then, when needed, sharing them across from your computer to Connect or to Shiny apps or wherever? I think lots of questions there, not a lot of answers currently.

## Sharing data analyses with Posit Connect

**Sanjay:** Hi, Hadley. One thing which always intrigued me is our company always looked at purchasing the Posit RStudio Connect or Posit Connect, but we never got a proper sales pitch. Could you articulate what advantages Posit RStudio Connect has over the open source version, please?

**Hadley:** I would say the reason why you want Connect, or its main value proposition to me, is it helps get your data analyses out of the hands of data scientists and into the hands of decision makers. At the end of the day, it doesn't matter how awesome you are as a data scientist unless you can show your results to people, your analyses to people in your organization who need them.

![Hadley is seated in the same room, with a bookcase and framed pictures behind him.](images/01060.jpg)

Connect is really about publishing whatever you're doing in R to a form that other people in your organization can see, whether that's Shiny apps or R Markdown or Quarto documents, or if you want to turn those into a scheduled report so that people are getting emailed at 9:00 a.m. every day with the latest results from your dashboard. It's all about sharing what you're doing as a data scientist.

Ideally, the goal of Connect, which we're not 100% of the way there, but we're trying to get there in the long run, very much the goal is to do that just by pushing a button in your RStudio. Wherever you're doing the analysis, it should be a single click or a single function call to get that up.

You can stay focused on the data analysis rather than having to worry about running a web server, securing a web server, making sure all the authentication is working, making sure your email jobs are getting sent out correctly, and when those jobs fail that you get notified that they didn't work, and all that kind of stuff, which is really necessary for a product like this to work, but probably you don't care about as a data scientist. Thinking about it just gets in the way of doing your most important work.

**Sanjay:** But quite a lot of it is achieved from RStudio open source server also, isn't it?

**Hadley:** Yes, you can be doing the analysis in the open source products, but there's no open source tool that's quite the same as Connect. You can certainly string it together with a bunch of different open source products, but I think our belief would be it's going to cost you much less time and much less money to buy this thing that we have built, where the cost of building it is amortized over thousands of customers, rather than you having to pay that cost yourself by developing the open source solution from scratch.

## The values behind Posit's culture

**Libby:** Sure, I'm always swooping in with the touchy-feely questions. When JJ was on, he gave you a lot of credit for the culture at RStudio, now Posit, and so I was wondering if there was anything that you did, any steps that you took to make sure that RStudio moved that direction or could embody the stuff that you hoped culture-wise?

![Libby, wearing pink glasses and wired earbuds, gestures as she speaks on camera.](images/01220.jpg)

**Hadley:** I'm laughing because I think that's classic JJ, because I think he's way more responsible for the culture than I am. But I will say I think the thing that both JJ and I share is that I think while we are both really good programmers, we don't believe that makes us better human beings in any way. It's just a skill that we happen to have. And I think, as people with these skills, it's our responsibility to help the people that we can help with them.

It's been so wonderful working with JJ and Tareef and the whole leadership team at Posit over the last 10 years, because I think that those values are really strongly instilled now in our company culture, that we try and do the right thing. We're a B Corp because we don't want to optimize for short-term profits. We want to be in this for the long term. We want to be able to make the right decisions that help us out and the community out in the long term, not just do what's exigent in the moment.

## R as a glue language for data science

**Rachel:** What gaps do you see in the R ecosystem? For example, most deep learning and AI applications are built with PyTorch, TensorFlow, and Keras. Do you see R catching up?

**Hadley:** I don't see R catching up there. I think there's such a huge community in Python that R is never going to catch up. And that's fine. R doesn't have to be good at everything. R is not Python. R can be good at a set of really important tasks. It doesn't have to embrace everything.

It can do that because R is fundamentally this sort of glue language, that there's no sense amongst R users that R must be the only language you use. You use it as much as it helps you, and then you use tools like reticulate to talk to Python and a lot of the built-in stuff for talking to C and C++, and new stuff for talking to Rust and Go. You talk to whatever systems your data lives in from R, and then you benefit from this environment that I believe is unparalleled for fluid, interactive data exploration.

![The speaker sits in front of a bookcase, wearing a black shirt and earbuds. No slides or code are shown.](images/01382.jpg)

## Getting Quarto books print-ready

**Rachel:** When writing books using Quarto, are there any helper packages that you would use to help format those files to look like books? And how do you get those Quarto files print-ready?

**Hadley:** That's a good question, and the answer depends a lot on exactly what your target is for the book and where your skills lie. For the cocktails book, that's self-published, hopefully, obviously. I'm not signing up with Cocktail Book Publishers. A lot of that is custom. It uses Quarto, but it had a lot of customization with LaTeX, using my limited LaTeX skills and much googling and some ChatGPT to get things working.

But other stuff, like if you're publishing with O'Reilly, now Quarto can output to AsciiDoc, which is what O'Reilly uses. Other publishers, like more scientific publishers, you'll need to create a PDF, typically using LaTeX, and then you'll need to do some customization yourself. I think that toolchain from LaTeX to PDF is still the best-formed route. Obviously, it requires some understanding of LaTeX.

I will say that it's impossible to gain any meaningful understanding of LaTeX without probably decades of work, but fortunately, googling and copying and pasting and some fair amount of frustration will typically find what you want, because pretty much everything you want someone has already done. It's a matter of finding the right snippet to paste in and hoping it doesn't conflict with the other snippets you've pasted in.

I think LaTeX is definitely in the past. I think we're seeing more tools like pagedown where you can render PDF-quality outputs using HTML engines. That solves one set of problems and introduces another. Now you've got to learn some CSS for customization, but I think we'll see more and more of that in the future.

![The speaker appears on camera in the same room; no document or software is shown.](images/01532.jpg)

I still think the primary version of my books is the online version. I think that is what most people read, and I think about the physical books as a nice offshoot that I honestly don't really care about because I do not read physical books anymore. I know some people do, it's nice to have them, but the online version I think is so much more important.

**Hadley:** Can I pull one out? Someone asked you about these.
**Rachel:** Which are embroidery hex logos by Charlotte Galpin. I have a lot of, I don't know, things like that that you might see—my crochet distribution, Halloween plushie.

I'm thinking back to the hex dress that I saw at the RStudio conference one time, all the amazing things people make with the hexes. I think the most impressive conference-related thing I saw was someone had tidyverse hexes painted on their nails that they'd done themselves. That was really impressive to do at that scale.

## Operating Posit as a B Corp

**Alan:** I'm curious, Hadley, if in the B Corp landscape, are there peers that look like Posit or doing similar things, or are you alone? And what's that like to either have some sort of well-trodden ground to follow, or is it figuring out every day, strategically, what does Posit as a B Corp do in this kind of situation? And I'm curious if that's liberating or if it's terrifying. What's that like to think about operationally being in that space?

**Hadley:** I'd say we do some benchmarking against other B Corps in the places where benchmarks are typically available. I know we do our employee satisfaction surveys, we benchmark those against other B Corps. But I don't really know if there are B Corps like us. I suspect there are not. There's not that many software B Corps, there are not that many open source companies.

I guess that feels more freeing to me than worrying. Certainly a lot of what we do is a standard software business playbook. But at the same time, it's more about removing this drive to optimize short-term profitability that gives us the room to do the things that we believe to be right, as much as possible. What is right is a very complicated question, especially as the size of the company grows.

![The speaker faces the camera with books and framed pictures behind him.](images/01760.jpg)

But certainly we have more freedom to think about that and act on that. And while certainly we still make mistakes, I think everyone is trying their absolute best.

## Turning pain points into packages

**Ian:** You've taken a lot of solutions to massive pain points that are challenging and non-obvious. I know if I tried to do something like ggplot2, I would make no progress whatsoever. I wonder, how do you find your starting points for implementation? Where do you start from and how do you measure your progress and make sure you're moving towards your end goal?

**Hadley:** Good question. It feels like a lot of the packages that I work on have this sense of inevitability about them, that these are things that frustrate me and typically have frustrated me for years before some kind of solution crystallizes in my head. Then it's a matter of a lot of iteration.

![The speaker smiles and looks to one side while seated in front of the bookcase.](images/01832.jpg)

I think one of the huge advantages I have is that there's a community of people who are willing to try out whatever crap I produce and give me feedback and tell me, like, “This doesn't work,” or “I don't understand this,” or “This is inconsistent with other tidyverse things.” I find that interaction personally highly motivating, that when people care enough to critique it, I find that to be motivating.

I think that's, I don't know, some weird part of my brain that is collecting these little pain points and after a while realizing that all of these pain points, maybe there's some root cause that I can fix all at once. Other times it's like, let's knock them off one by one and then hope something falls out. I still feel like a lot of packages, there's a sort of compulsion to create them that occurs inside of me at some points in my life.

**Ian:** It feels like you're a force of nature then.

## Motivating people to use tidy data

**Rachel:** Do you have any recommendations for teaching non-coder data generators that it's good to use tidy structured data so we can use their data so much more easily?

![A woman wearing earbuds appears on camera as she asks about encouraging non-coders to use tidy, structured data.](images/01948.jpg)

**Hadley:** I think the challenge with teaching anything like this is always you have to figure out what are the benefits to them, not what are the benefits to you. Because the benefits to you are typically very obvious but are not motivating to other people. You need to figure out, what's some angle whereby adopting these new ideas, can they save themselves work or can they produce something cool?

Maybe if you can't find any way that it's going to save them work, maybe there's something you can do with the tidy data automatically to produce some kind of useful plot or motivating figure that will help them say, “Oh, this is kind of fun.” I think try and make it easier or try and make it more fun. Anything else, it's a hard road to get other people to change their minds and to change their processes.

## Making MLOps easier with Posit

**David Meza:** I had two questions. One of them was around tidymodels and vetiver. You've done a lot of good work on trying to expand the MLOps in an organization. Any thoughts about what may be happening in the future, how we can get better MLOps in an organization using Posit?

**Hadley:** That's a good question. I think our hope is, as we get better at integrating our open source tools and our professional tools, some of that will happen naturally. I think that's one of the things we struggle with as an organization, is how do we help these fairly disparate teams with quite different cultures work together and create solutions that work for people out in the real world?

I think that feels to me like where the missing pieces are. We want to deliver these end-to-end solutions which just work. If we can make model deployment and monitoring really easy for people, hopefully people will use it more.

**Rachel:** Thank you. I think a lot of chat about hex tattoos, different Posit and RStudio tattoos in there.

**Hadley:** Not exactly tattoos. I'll show you this other one of my favorites. This is a gift from my friend and colleague Winston. It says, in case it's hard to see that, “In case of emergency break glass.” And it's brass knuckles with “tidy” on one and “data” on the other.

![The speaker holds up a glass-fronted box containing brass knuckles labeled “tidy” and “data.” The glass reads “In case of emergency break glass.”](images/02106.jpg)

## Choosing which packages join the tidyverse

**Jake Riley:** I know that there's other packages under the tidyverse, like lubridate was a separate package that you would have to load instead of tidyverse, but it's now included. I was curious how you pick which packages come along, and I'm hoping glue is next.

![The speaker appears on camera during a question about how packages are selected for inclusion in the tidyverse.](images/02141.jpg)

**Hadley:** Glue is not next because you can already get to it using `str_glue`, because that's what we import it through. Glue is a little bit of a tricky candidate—well, maybe. I think glue, I don't know, glue feels too small to be at this level, especially when you can get to 95% of the functionality via `str_glue`.

Generally, I don't see much likelihood that tidyverse membership is going to change in the next couple of years, because getting lubridate into the tidyverse has been a goal for something like five years now. Finally, all the various bits that we had to deprecate and fix in various places felt mature enough that we could pull the trigger on that. But for something else to be added to the tidyverse, we'd have to start work now and it would happen in a couple of years, and there's nothing on the table currently.

## Building company buy-in and maintaining packages

**Rachel:** Ben asked, “While I'm bought into developing open source packages to help deliver better processes, any advice to those of us doing that development in getting their company buy-in?”

**Hadley:** Again, you've got to give some benefit to the people using this. You've got to either remove pain or add pleasure in some way. Because if you can't do that and you're not someone's direct supervisor with a lot of direct power over them, it's hard to get people to change.

![The speaker sits in front of a bookshelf while discussing the need to make a new tool beneficial to its users.](images/02241.jpg)

The way I think about the tidyverse is, how do we give people some quick wins so they can be motivated to do the slower wins, where they're going to have to learn more, like learn some new ideas or some new tools, so that you build up some equity with that person? They've bought us some trust that you've helped them in the past and now they're willing to invest a little bit more time before they see the payoff. But in the early days, it's all about delivering payoffs as quickly as possible.

I think if you're doing your company's first R package, the easy pain points are, like, make themes for your company corporate style guide. Make a ggplot2 theme, make an R Markdown or Quarto theme, make a Shiny theme that people can use to get something that's reasonably close to whatever your corporate style guide dictates. That feels like an easy win for people because it makes them look good inside the corporation and because you've put in all this hard work, it's like three seconds for them to type the right function name to get the right theme.

I think the other bit is, make it easy to get access to data. Set up some wrappers around DBI connections to the most important data sources, provide some conventions around authentication so that stuff works, so that they're not struggling: what package do I need to install? What's the password? Where's the path I need? Give them a list of the top 10 most common data sources and people will love you by and large.

**Britney:** I had a similar question to Ben and maybe I'll try to phrase it a little differently. When you are thinking about developing maybe that first package for your company or something of that nature, once you've identified the things that you think would be useful for people, do you have a philosophy or a way in which you approach putting things together?

Because I know one of the pain points is as you're developing you realize, “Oh, the way I did it originally doesn't quite work and I have to tear it down and build it back up again.” I don't know if you have lessons learned from developing so many packages that we can learn from.

**Hadley:** I think it's a tough one because I think as a team we have got vastly better at dealing with deprecations and breakages. I was reminded of this recently because I had to rebuild the first edition of *R for Data Science* and it worked. Five years later all the code in that book still works, which is certainly not true five years ago: if you tried to do that with five years of code in the tidyverse, it wouldn't have worked.

I think that's obviously great to have, but it's also a huge amount of extra work to do that. We can afford to spend that work because now we're a team of—at least my team is six-plus full-time people who can spend our time thinking about this. Because I think when you're in an environment of scarcity, when you've only got so much time that you can take out of your everyday job to invest in writing a package, it's really tough to balance: how do I add new stuff versus making sure the old stuff continues to work?

I don't have any great advice there. I think again some of it's about building up trust. Give people some wins so that when you do inevitably break stuff, either accidentally or on purpose, you've got some kind of cushion so people aren't going to get really angry with you right away. They're going to be like, “Okay, well, there's a little bit of suffering now, but this person saved me so much time that it's not so bad.”

But it's really hard and particularly as you're starting out, you're going to make mistakes. That's inevitable. You're going to do things that when you look back a year later you're like, “Why on earth did I do it that way?” Now you want to rip out the whole thing and write it from scratch. I think that feels horrible, but you have to remember, that's great because it means you've grown immensely as a programmer.

Certainly if you have my kind of mindset, you have to resist the temptation to rip things out and redo them as much as possible and focus on making the next generation better rather than breaking what people already have. I don't have any great answers there, but I think you've got to think about those tensions of how do I keep my forward velocity while getting better as a programmer, while evolving over time, but also thinking about how do you make the things you did a long time ago better.

## ChatGPT for programming and learning

**Rachel:** Ian asked about ChatGPT, “What is your opinion on how it will evolve the data scientist's role in an organization?”

**Hadley:** I will caveat my remarks with, I would say 99% of my ChatGPT use is entirely frivolous. I use it to make things rhyme. I use it to make things sound like pirates. I use it to make things sound like Southern grandmas who use a lot of country folk sayings. I use it to make acrostics of people's names. I use it now with the finest person I work with. I submit requests exclusively in the form of office screenplays.

I don't know, I think it's incredibly fun for stuff like that. When I have tried to use it for programming, it's been hit or miss. Sometimes it's great and sometimes it spits out something that looks totally plausible but is utterly wrong.

It's hard for me to tell: is that ChatGPT today and in a year's time it's going to be much better, or is it going to be like self-driving cars where they're always coming a year in the future and we never quite get there? Self-driving cars is something I think about a lot because I have a Tesla, and whenever I park it in the garage it thinks the random collection of tools hanging on the wall is a semi about to crash into us, and I'm like, it can't even handle this and people say we're going to have self-driving cars.

I don't know, it's hard for me to say. I'd say overall I'm a skeptic. I think it is going to be useful. In some ways it's going to be really useful when you're learning because you can take the things that are words in your head and spit them out and say, “How do I … the x-axis labels on a ggplot?” and you get something pretty reasonable, which makes it super useful for learning.

But at the same time, as you're learning, it's going to spit out stuff that looks totally plausible but is totally wrong, and you're in the worst possible situation to try and figure out what's going on. I don't know, we'll see. I think it's super exciting. I have a lot of fun with it, but I do not use it at all professionally yet.

**Rachel:** It seems like there's a lot of people who think those are great use cases of it, the way you're using it. Let me go over here.

![A smiling woman wearing wired earbuds appears on camera, with two windows behind her.](images/02731.jpg)

**Hadley:** I will say, we had a company meeting recently, we had some customers come on, and I took their bios and made ChatGPT make them rhyme, and the people were so impressed, so impressed. I'm like, I just made ChatGPT make it rhyme.

## Making R easier to use in the cloud

**Yu:** My question is, what's the implementation plan of R on cloud computing platforms? My team works in Azure, and using R there is very inconvenient at best.

Previously, before we moved to Azure, the work of my team, I would say, 70% in R, 30% in Python. After moving to Azure, it quickly changed to 70% in Python, 30% in R. Python is a very natural option for modeling and analysis there. Does Posit have any plan to change this in the future?

![A man wearing glasses and a headset appears against a plain wall as he describes his team’s shift from R to Python.](images/02784.jpg)

**Hadley:** I don't know if change is quite the right phrase because I don't know if we have the power to do that, but certainly what we are trying to do is make R as easy as possible to use everywhere you can possibly use it. I think thinking about, as more and more people move to cloud computing, how can we make it easy to get set up and get configured and make things just work is really important.

I know one example at the moment is we're working on a partnership with Databricks to make using R inside Databricks clusters much, much easier. It certainly seems like there's a lot of challenges getting things set up there that folks have solved on the Python side, and no one has put the time into solving on the R side. I'm hoping that, as a company, we'll continue to invest in those opportunities, make it easy to use for everyone.

## The rewards and challenges of maintaining ggplot2

**Lisa:** How do you feel about having so many people contributing to that package and all the add-ons that have come from it? Any things that amazed you, and then on the opposite side, any major frustrations?

**Hadley:** I think the thing that blows my mind about ggplot2 is it's coming up to its 18th birthday fairly soon, so I'm joking about that'll be time to emancipate it, and it's going to have to survive by itself from now on. Realistically, I'm not that involved in the day-to-day management of ggplot2 anymore. That torch has been passed to Thomas Pedersen.

![Hadley smiles on camera, seated in front of shelves filled with books and other objects.](images/02891.jpg)

I guess, I don't know, four years ago, I was sick of maintaining ggplot2. A long time ago, I was sick of maintaining it, I hired Thomas, and now Thomas is getting sick of maintaining it, so we've got to figure out what to do next.

But maintaining something that is so popular is both a blessing and a curse. It's incredible to know that literally millions of people have used it, and it's helped them make graphs and make their life easier, but it also is immensely challenging to make any changes because so many people rely on it now and are used to the defaults.

I don't know if I can quickly pull this up, but the most popular page on the ggplot2 website is the `geom_bar` documentation, which 15,000 people have read in the last month. There are not many ways you can have more of an impact on people's lives than by looking at that page about bar charts and thinking, how can we make that better? But at the same time, those changes tend to be small and incremental, so it's also fun to embark on completely new projects that no one uses, so you're free to do whatever you want.

In some ways, I think the ecosystem of packages takes a combination of those strengths and those weaknesses because ggplot2 can stay the same and stable, whereas you can continue to build on top of it with these packages that fewer people use but are also much easier to change and flexible. I definitely have mixed feelings about this. It's awesome when people use my stuff, and that feels so good, but it's also like, oh, now I have to answer their questions, and I can't just change things willy-nilly, so I also do like working on things that no one uses. That's a different kind of fun.

## Protecting focus time for creative work

**Rachel:** Hadley, something that stood out in my mind that I've learned from you from the internal company calls is how you handle focus time and the way you manage your own time, and I thought it might be helpful to chat about that and to share how you think about that.

**Hadley:** One funny anecdote: I gave a talk about this idea of focus time a couple of years ago, probably now, at the company, and I was like, I feel like the truest expression of my philosophy would be to say, no, I'm not going to give a talk about focus time because that's going to interrupt my work for the day. But I really try to create a lot of time for uninterrupted work because I think programming is fundamentally creative work, and finding the time to process and think things through is really important.

What I do currently is, every day, as I said, the first thing I do, I get up and write for a couple of hours or an hour at least. That's the time of the day where I am most productive, and so I want to spend it on the things that I think are most important, not the things that are necessarily most urgent.

Then I have a team, so I have to talk to them, and I have to talk to my colleagues at Posit, who of course I love talking to, but it means I can't do other work. My compromise is I've blocked two days a week off on my calendar, Tuesdays and Thursdays, where I try really hard not to do meetings. Sometimes if there's a bigger meeting that has 15 people and it's impossible to find a time otherwise, I'll do it, but I'm generally pretty good about keeping those days clear so I can tackle bigger problems, and I think that's really important.

![Hadley speaks from the same room, with bookshelves and framed pictures behind him.](images/03153.jpg)

It's challenging because when you've got a big four-hour block of time, you still have to train yourself to resist the temptations of TikTok and Mastodon. Certainly, the temptation of Twitter has been totally removed from me these days, so I guess that's good. But certainly, you have to train yourself hard to stay focused on one thing and not give in to all of the other more fun distractions that you have around you. But giving yourself that space, I think, is really important.

## Books on design and historical visualization

**Rachel:** Are there any books you'd recommend to this audience here or resources you'd recommend that have been useful for you in your career?

**Hadley:** Let me see if I can find the ones I like the most. I keep them around. This is one of the books that has inspired the tidyverse design book. It's called *A Pattern Language*. It's a book about architecture and how you design houses.

It's a very thick book, but it's designed to be skimmable. I think it's fun and interesting to read about, and this system of describing all of these components at different levels of hierarchy and how you can join them together, I think, is very much connected to programming. I'll also say one reason I stopped reading physical books is I look at these books now and I'm like, oh my God, why is the font so small? But it's because I am becoming middle-aged and becoming increasingly short-sighted, which sucks.

![Hadley speaks from a room with a bookcase behind him; he is not holding the book.](images/03285.jpg)

I think that's the book I've been thinking about the most lately. Some of the other ones, I guess I've gotten rid of because I have limited book space, and I'm keeping these.

Also, this collection of fairly historical books—this is from 1923—because when you look back at what people were doing 100 years ago, I think it's really revealing that in many cases, the quality of visualizations has not improved that much. The quality of the best visualizations has not improved a huge amount in the last 100 years, but the ease of making them—now you can whip out 15 variations in ggplot in 15 minutes, whereas before you would have had to painstakingly draw them all out with pen and ink. I think it's interesting to reflect on that and what's changed in visualization in the last 100 years.

## Bringing Posit's “it just works” approach to Python

**Rachel:** What's something that you're most excited about as you think about the tidyverse and Posit going forward?

**Hadley:** I am legitimately really excited about us embracing Python more. I'm still not going to be using Python, but I went to a Python conference recently and talked to a bunch of people using Python, and I'm excited about helping out all these Python-using data scientists because it feels like Posit, it just works type stuff. There's a huge scope there, and I'm excited to help spread that Posit way of doing things, the Posit community, how we think about people, and try and spread that further in the world.

**Rachel:** Thank you so much, Hadley. Is that our new slogan, “It just works”?

![A woman wearing earbuds smiles at the camera, with two windows behind her.](images/03430.jpg)

**Hadley:** I think it should be. We're certainly not there everywhere, but I think that's what the best experience you can deliver is: you try something out and it works, and people stop remarking on that because it just works and they don't have to think about that.

I will say I think some of the best packages that me and my team have created are almost invisible because they make problems go away and you never need to think about them, you never need to know about them because that's some pain you never need to experience. And then you can listen to all the old farts cranking on about how terrible it was back in the day and how they had to trudge barefoot to school in three feet of snow and listen to their stories and be happy you don't live in that environment anymore.

**Rachel:** Thank you so much again for joining us today, Hadley, and thank you all so much for joining the hangout today and making the space what it is. Pretty impressive to have over 200 people on a Zoom call and not have to worry about what's happening, and thank you all for monitoring the space too.

**Rachel:** If this was your first hangout, we would absolutely love to have you join us again. They happen every Thursday, same time, same place. I'll put the link again where you can add it to your calendar. Next week we'll be joined by Mike Lopez, senior director of football data and analytics at the NFL, so he'll be our featured leader next week.

If you have any questions about it or want to reach out to me, feel free to connect on LinkedIn as well. Thank you all so much for joining today, and have a great rest of the day, great rest of the week. Bye, everybody.

**Hadley:** Thanks, Rachel. Thanks, everyone. Bye.
