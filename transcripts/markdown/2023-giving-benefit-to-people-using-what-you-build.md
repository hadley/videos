# Giving benefit to people using what you build

Happy Thursday, everybody, and welcome back to the Data Science Hangout. Let's see if we remember how to do this today. We were on a little bit of a break for July, but so excited to see everybody back here. Hope everyone's having a great week.

If this is your first time joining us today, I know this is a pretty big group here today, so it's so nice to meet you. Thank you for spending your Thursday with all of us.

If we haven't met yet, I'm Rachel Dempsey. I lead our pro community here at Posit, and the Data Science Hangout is our open space to chat about data science leadership, questions you're facing, and getting to hear about what's going on in the world of data across different industries. And so every Thursday, we feature a different data leader from the community, and together we're all dedicated to making this a welcoming environment for everybody.

So we love hearing from everyone in this environment, no matter your level of experience or area of work. This is a casual conversation with us all here, so it's totally okay to just listen in, too. But there's always three ways that you could jump in and ask questions or provide your own perspective, too.

You can jump in by raising your hand on Zoom. You can put questions in the Zoom chat, and feel free to always put a little star next to it if you want me to read it instead. Maybe you're in a coffee shop or something. Or I could call on you to ask your question and introduce yourself.

And then lastly, we also have a Slido link where you can ask questions anonymously, and Hannah or someone from the team will share that in the chat. Oh, you already did. Thank you.

Well, I am so excited to be joined by my co-host today for the Data Science Hangout, Hadley Wickham. Hadley is Chief Scientist at Posit and builds tools to make data science easier, faster, and more fun. You might know Hadley's work for packages like the tidyverse, including ggplot2 and dplyr, and much more.

But Hadley, I'd love to have you introduce yourself, maybe tell us something you like to do outside of work, too, and a little bit about what it means to be Chief Scientist here at Posit.

Sure thing. Thanks for having me, Rachel, for finally inviting me. It's starting to get a little hurtful, but glad I could finally make it.

So, outside of work, I'd say I have a dog. It's Lola. She's a 13-year-old Shar-Pei, and that's pretty much what she does these days, is sleep. I write books. This is one of my books that I wrote recently, the cocktail book, because I'm also really into cocktails.

This was, because I'm me, all the data for the cocktails is stored in a YAML file, and then it uses Quarto to turn it into a book. I'll show you. It has, like, a table of contents. The primary organization of the book is by spirit, but because I'm extra, it also has one index that lists all of the primary ingredients in the cocktails, so if you want to find something to use orange liqueur.

And then finally, it has an index by name, so if you remember the name of the cocktail and want to find it. So these were fixing the things that annoy me about cocktail books, that you can never find the cocktail that you're looking for because they're ordered in some arbitrary thing and the indices are so bad. So thanks to the power of Quarto and LaTeX and MakeIndex, it was really easy to make a super highly indexed book with a few R scripts.

I have to ask you, what's your favorite from that book?

The cocktails I'm enjoying the most at the moment are not actually in that book because I only discovered them recently, and I can't remember what it's called, but it's an equal parts cocktail: there's rum, falernum, yellow Chartreuse, and lime juice. And Rum Fire is this kind of crazy overproof Jamaican rum.

Sounds great. I see there's a lot of fans here in the chat. But Hadley, would love to have you share with everybody here, what does it actually mean to be Chief Scientist at Posit? What do you do on a daily basis?

Good question. So these days I manage a team, the tidyverse team, who's responsible for not only the tidyverse packages, but also many of the packages in the package development ecosystem, so testthat and devtools, usethis and roxygen, and then also some lower-level packages that underpin these things, which often live in the r-lib GitHub organization.

But management is not my passion. I would say I do okay, but it's not what I really enjoy and it's not where I want to spend my time. So I try and still spend as much time as I possibly can writing both code and books.

So I recently realized I just felt like I hadn't been getting that much done, and I sort of recognized that felt like it was probably mostly in my head, but then I realized the key reason I felt that way is I wasn't working on a book project. When I am working on a book, I always get up and that's the first thing I do for the first hour or two in the morning. And now I seem to be addicted to writing books, so that when I'm not writing a book, I feel weird and uncomfortable. So now that I've started work on the next book, which is going to be called something like *Tidy Design Principles*, things are feeling much better.

So yeah, I do some management, I like writing books, and then obviously writing R code. And recently the packages I've been working on are not tidyverse packages, but I've just been diving in around Posit, various open-source packages, and seeing where I can pitch in and help out. So about a year ago, I guess, or longer, I helped out on the pins package, and then more recently I've been working on the rsconnect package, which helps you deploy your apps to Connect, and the renv package, which helps you create reproducible environments for your R code.

So if anybody ever feels like you're not doing enough, write a book, right?

I will say my advice for writing a book is that it's easy—or it's simple, I should say—you just have to write for an hour every day for a year, and at the end of it you have a book. And as far as I know, no one has ever successfully followed that advice, so not very good advice.

So we have a really big crew here today, so I'm going to repeat how people can ask questions and jump in too, because I know a few people joined after. It's so nice to see you all here. If this is your first time joining, so nice to meet you. This is an informal, casual conversation with us all here, so you can ask questions and chat with us in a variety of ways.

So you could raise your hand on Zoom and I'll be able to see that. You can put questions in the Zoom chat, and then Hannah will share a Slido link again here where you can ask questions anonymously too. Just want to make sure I said that in case somebody joined after I put it there. But I see Mike Smith, you had a question in the chat. Do you want to jump in here first?

Yeah, thanks. I don't know if you can answer it directly, Hadley, but if you can kind of give us a feel for it. So the tidyverse is huge. It's a massive number of packages, massive number of developers. How does Posit kind of herd the cats in making sure that all of these different development pieces come together and work together effectively?

Yeah, I would say most of that is just we talk a lot amongst the team, and we talk pretty frequently about, when we're designing APIs, why do we favor this design over that design? If we've got something that's important or complex, that's something we'll talk over in a team meeting.

And having multiple people think about these problems, I think, is just the key, because it really is past the point where any one person can keep it all in their head. And it's very easy to accidentally introduce inconsistencies because you've forgotten how some function you wrote 10 years ago works. We're a pretty close-knit team that works closely together; that's really important.

The other thing which I'm working on, which I can pop a link to in the chat, is this book called *Tidy Design Principles*, which is where I'm trying to write up some of these principles. It's useful for us because we encode them in writing and we can look them up, but it's also hopefully useful for the community, so you can both see the patterns we follow and get more of a glimpse into how we think about these things. So the goal is to have both these are things you should do, but also this is what we were thinking when we designed this interface.

Like, these are the things, these are the trade-offs we considered, these are all of the options we considered, this is why we rejected this one or preferred this one. And then, looking back now, did we regret those choices? Would we have made different choices if we knew then what we knew now?

I was waiting to see if you had a follow-up there. Mike, I saw you nodding.

Talking is definitely the A1 tip. But I can imagine from a project management perspective, it must be difficult to ensure that all of these things just—because they're like Lego pieces. You want them to just clip together, right?

Yeah, yeah, it's definitely something we spend a lot of time thinking about.

So I see quite a few questions starting to come in now here. Andy, I see you asked a question in the chat about some of the books. Do you want to jump in here?

Yes, thanks. Hadley, I saw you, I think, post on LinkedIn the other day or somewhere about the upcoming book. Is there a difference between the design principles and, say, like, the R Cookbook or R Recipes, or is it kind of an extension of those?

Yeah, so I don't know, I've written a lot of books about R now, but I would say, like, I think of *R for Data Science* as if you want to learn how to do data science in R. *Advanced R* is if you want to learn how R works as a programming language. And there's kind of this gap in between them.

Like, how do you go from someone being just a data scientist who's analyzing individual datasets to someone who's starting to design kind of bigger pieces of code, like functions that you can use in multiple analyses? Or maybe eventually you collect enough of those functions, you want to do a package. So when you're writing a function, what do you think about? How do you pick the arguments? How do you name the arguments? How do you choose how they should interact?

So this is a book that you've got to be fairly far along in your journey with R and data science, because now you're wanting to write bigger functions. But I think this is a gap in the current selection of R books, which compared to other programming languages just have far fewer books on kind of general programming topics like design.

Thank you.

Okay, I'm going to ask a question over from Slido, and as a reminder, you can ask questions anonymously there too. The one was, have you learned anything particularly noteworthy about the Python community and/or space since Posit's rebranding?

Yes. I don't know how to put this without seeming mean, but it just feels like the Python data science space is just like, so hard to do data science in Python. There's so many things that are annoying, from the environment management problem to doing things that I feel like they should be simple in pandas. I don't know, I continue to be amazed that people are as productive as they are in Python with the tools they have on hand.

And so I think one of the things I'm kind of excited about as Posit starts to contribute to this space is how can we kind of bring our magic of, like, it just works into this space so that people can just do data science in Python without having to worry about all of these kind of extraneous things that aren't that interesting to data scientists.

Thank you. Smita, I see you had asked a question in the chat. Do you want to jump in here?

Yeah, so Hadley, this is a question for Hadley. When you design packages, how do you factor in security given the increasing number of hacking and other attacks that are happening in the enterprise space these days? Thank you.

Yeah, security is a difficult one because I think in most of the tidyverse it just doesn't really apply. Like, you don't have to worry about security in ggplot2, for example. We think about it more in the packages that require authentication. So typically, when you're getting data, whether that's from an API or a database, you're going to need to store those credentials somehow.

And one of the things I've been thinking about in particular recently as I've been working more on using our pro products is how do you make sure those credentials travel kind of both seamlessly and securely from wherever you're doing the analysis to wherever you're deploying the analysis? So currently I think we're at the stage where it's a lot around, like, how do we help our users learn the right conventions? Like, you should never be typing your password into the console because if you do that, it's easy for it to end up saved in your `.Rhistory` file and it's easy to accidentally commit that to Git, and now you've shared your password with a much wider range of people than you should be.

So at the moment there's, I think, a lot of use of environment variables, which are a little bit safer, at least because you're not storing them literally in your code. But how can we do better at providing tools for saving those securely and then when needed, like, sharing them across from your computer to Connect or to Shiny apps or wherever? So I think lots of questions there, not a lot of answers currently.

Sanjay, I see you had a question in the chat earlier too. Do you want to jump in here?

Yeah, hi, Hadley. One thing which always intrigued me is our company always looked at purchasing the Posit RStudio Connect or Posit Connect, but we never got a proper sales pitch. Could you articulate what advantages Posit RStudio Connect has over the open source version, please?

Yeah, so I would say the reason why you want Connect, or its kind of main value proposition to me, is it helps get your data analyses out of the hands of data scientists and into the hands of decision makers. And at the end of the day, it doesn't matter how awesome you are as a data scientist unless you can show your results to people, your analyses to people in your organization who actually need them.

And so Connect is really about publishing whatever you're doing in R to a form that other people in your organization can see, whether that's Shiny apps or R Markdown or Quarto documents, or if you want to turn those into a scheduled report so that people are getting emailed at 9:00 a.m. every day with the latest results from your dashboard. It's all about sharing what you're doing as a data scientist.

And ideally, the goal of Connect, which we're not 100% of the way there, but we're trying to get there in the long run, very much the goal is to do that just by pushing a button in your RStudio. Wherever you're doing the analysis, it should just be a single click or a single function call to get that up.

So you can stay focused on the data analysis rather than having to worry about running a web server, securing a web server, making sure all the authentication is working, making sure your email jobs are getting sent out correctly, and when those jobs fail that you get notified that they didn't work, and all that kind of stuff, which is really necessary for a product like this to work, but probably you don't care about as a data scientist. And thinking about it just gets in the way of doing your most important work.

But quite a lot of it is achieved from RStudio open source server also, isn't it?

Right, yes, you can be doing the analysis in the open source products, but there's no open source tool that's quite the same as Connect. You can certainly string it together with a bunch of different open source products, but I think our belief would be it's going to cost you much less time and much less money to just buy this thing that we have built, where the cost of building it is amortized over thousands of customers, rather than you having to pay that cost yourself by developing the open source solution from scratch.

Got it. Thank you.

Awesome, thank you. Thank you for all these great questions coming in. Libby, I see you just asked one that is getting so many hearts and reactions right now, so I'm going to have you jump in here to ask that.

Sure, I'm always swooping in with the touchy-feely questions. When JJ was on, he gave you a lot of credit for the culture at RStudio, now Posit, and so I was kind of wondering if there was anything that you did, any steps that you took to kind of make sure that RStudio moved that direction or kind of could embody the stuff that you hoped culture-wise?

I'm laughing just because I think that's classic JJ, because I think he's way more responsible for the culture than I am. But I will say I think the thing that both JJ and I share is that I think while we are both really good programmers, we don't believe that makes us better human beings in any way. It's just a skill that we happen to have. And that I think, as people with these skills, it's our responsibility to help the people that we can help with them.

And it's just been so wonderful working with JJ and Tareef and the whole leadership team at Posit over the last 10 years, because I think that those values are really strongly instilled now in our company culture, that we try and do the right thing. You know, we're a B Corp because we don't want to optimize for short-term profits. We want to be in this for the long term. We want to be able to make the right decisions that help us out and the community out in the long term, not just do what's exigent in the moment.

Thank you. Okay, jumping over to one on Slido: What gaps do you see in the R ecosystem? For example, most deep learning and AI applications are built with PyTorch, TensorFlow, and Keras. Do you see R catching up?

Yeah, I don't see R catching up there. I think there's just such a huge community in Python that R is never going to catch up. And that's fine. R doesn't have to be good at everything. R is not Python. R can be good at a set of really important tasks. It doesn't have to embrace everything.

And it can do that because R is fundamentally this sort of glue language, that there's no sense amongst R users that R must be the only language you use. You use it as much as it helps you, and then you use tools like reticulate to talk to Python and a lot of the built-in stuff for talking to C and C++, and new stuff for talking to Rust and Go. You talk to whatever systems your data lives in from R, and then you benefit from this environment that I believe is just unparalleled for fluid, interactive data exploration.

Jesse, I see you had a question in the chat a bit earlier. Do you want to jump in here? And at some point, because we have so many, I might need to say first and last names. But it's Jesse Osman.

I can ask the question; if you want to add any context, feel free. But the question was, when writing books using Quarto, are there any helper packages that you would use to help format those files to actually look like books? And how do you get those Quarto files print-ready?

Yeah, that's a good question, and the answer depends a lot on kind of exactly what your target is for the book and kind of where your skills lie. So for the cocktails book, that's self-published, hopefully, obviously. I'm not signing up with Cocktail Book Publishers. And a lot of that is kind of custom. It uses Quarto, but it had a lot of customization with LaTeX, using my limited LaTeX skills and much googling and some ChatGPT to get things working.

But other stuff, like if you're publishing with O'Reilly, now Quarto can output to AsciiDoc, which is what O'Reilly uses. Other publishers, like more scientific publishers, you'll need to create a PDF, typically using LaTeX, and then you'll need to do some customization yourself. I think that toolchain from LaTeX to PDF is kind of still the best-formed route. Obviously, it requires some understanding of LaTeX.

I will say that it's impossible to gain any meaningful understanding of LaTeX without probably decades of work, but fortunately, googling and copying and pasting and some fair amount of frustration will typically find what you want, because pretty much everything you want someone has already done. And it's just a matter of finding the right snippet to paste in and hoping it doesn't conflict with the other snippets you've pasted in.

I think LaTeX is definitely in the past. I think we're seeing kind of more tools like pagedown where you can render PDF-quality outputs using HTML engines. That solves one set of problems and introduces another. Now you've got to learn some CSS for customization, but I think we'll see more and more of that in the future.

I still think the primary version of my books is the online version. I think that is what most people read, and I just think about the physical books as kind of like a nice offshoot that I honestly don't really care about because I do not read physical books anymore. So I know some people do, it's nice to have them, but the online version I think is so much more important.

I love all this conversation happening in the chat right now too, and just want to say if you are joining us for the first time, that's where a lot of people end up meeting each other too and sharing helpful links with each other too, so feel free to jump in there. And thank you to the Posit folks in the back end who are helping me pull out some of the questions from there. Alan, I see you had asked a—oh, sorry, you go ahead.

Can I pull one out? Someone asked you about these, which are actually embroidery hex logos by Charlotte Galpin. So I have a lot of, I don't know, things like that that you might see—my crochet distribution, Halloween plushie.

I'm thinking back to the hex dress that I saw at the RStudio conference one time, all the amazing things people make with the hexes. I think the most impressive conference-related thing I saw was someone had tidyverse hexes painted on their nails that they'd done themselves. That was really impressive to do at that scale.

Absolutely. Alan, I see you had a question here in the chat. Do you want to jump in?

I do. I put in a couple, Rachel. I put in a specific one.

You could ask your favorite one, but I see that people were voting your B Corp question.

I'll go with the most recent one, yeah, the B Corp one. I'm curious, Hadley, if in the B Corp landscape, are there peers that look like Posit or doing similar things, or are you alone? And what's that like to either have some sort of well-trodden ground to follow, or is it figuring out every day, strategically, what does Posit as a B Corp do in this kind of situation? And I'm sort of curious if that's liberating or if it's terrifying. What's that like to think about operationally being in that space?

I'd say we do some benchmarking against other B Corps in the places where benchmarks are typically available. I know we do our employee satisfaction surveys, we benchmark those against other B Corps. But I don't really know if there are B Corps like us. I suspect there are not. There's just not that many software B Corps, there are not that many open source companies.

And I guess that feels kind of more freeing to me than worrying. You know, certainly a lot of what we do is just a standard software business playbook. But at the same time, it's more about removing this drive to optimize short-term profitability that gives us the room to kind of do the things that we believe to be right, as much as possible. It's not always possible to—you know, what is right is a very complicated question, especially as the size of the company grows.

But certainly we have more freedom to kind of think about that and act on that. And while certainly we still make mistakes, I think everyone is trying their absolute best.

Thanks, appreciate hearing that.

Ian Wares, I see you asked a question here in the chat. Do you want to jump in next?

Sure, I'll hop on real quick. And good afternoon, last name.

Oh, sorry. Can you tell me how to say it?

It's like Ferris, just with a W. So you've taken a lot of solutions to massive pain points that are challenging and non-obvious. I know if I tried to do something like ggplot, I would make no progress whatsoever. So I wonder, how do you find your starting points for implementation? Like where do you start from and how do you measure your progress and make sure you're moving towards your end goal?

Good question. It feels like a lot of the packages that I work on just have this sense of inevitability about them, that these are just things that frustrate me and typically have frustrated me for years before some kind of solution crystallizes in my head. And then it's just a matter of a lot of iteration.

And now I think one of the huge advantages I have is that there's a community of people who are willing to try out whatever crap I produce and give me feedback and tell me, like, this doesn't work or I don't understand this or this is inconsistent with other tidyverse things. And I find that kind of interaction personally highly motivating, that when people care enough to critique it, I find that to be really motivating.

So I think that's just, I don't know, some weird part of my brain that is just collecting these little pain points and after a while realizing that all of these pain points, maybe there's some root cause that I can fix all at once. Other times it's like, let's just knock them off one by one and then hope something falls out. Yeah, and I still feel like a lot of packages, there's a sort of compulsion to create them that occurs inside of me at some points in my life.

All right, so it feels like you're a force of nature then.

So a Slido question somebody had asked was, do you have any recommendations for teaching non-coder data generators that it's good to use tidy structured data so we can use their data so much more easily?

Yeah, I think the challenge with teaching anything like this is always you have to figure out what are the benefits to them, not what are the benefits to you. Because the benefits to you are typically very obvious but are not motivating to other people. So you need to figure out, like, what's some angle whereby adopting these new ideas, can they save themselves work or can they produce something cool?

And maybe that's, if you can't find any way that it's going to save them work, maybe there's something you can do with the tidy data automatically to produce some kind of useful plot or motivating figure that will kind of help them say, like, “Oh, this is kind of fun.” So I think try and make it easier or try and make it more fun. Anything else, it's a hard road to get other people to change their minds and to change their processes.

David Meza, I see you asked a question in the chat. Do you want to jump in here next?

I did, and I apologize, my video's not working. Hey, Hadley, how you doing?

Hey.

Good. I had two questions. One of them was around tidymodels and vetiver. You've done a lot of good work on trying to expand the MLOps in an organization. Any thoughts about what may be happening in the future, how we can get better MLOps in an organization using Posit?

Yeah, that's a good question. I mean, I think our sort of hope is, like, as we get better at integrating our open source tools and our professional tools, some of that will just kind of happen naturally. I think that's one of the things we struggle with as an organization, is like, how do we help these fairly disparate teams with quite different cultures work together and create solutions that work for people out in the real world?

So I think that sort of feels to me like where the missing pieces are. Like, we want to deliver these end-to-end solutions which just work. And if we can make model deployment and monitoring really easy for people, hopefully people will use it more.

Thank you. I think a lot of chat about hex tattoos, different Posit and RStudio tattoos in there.

Not exactly tattoos. I'll show you this other one of my favorites. This is a gift from my friend and colleague Winston. It says, in case it's kind of hard to see that, “In case of emergency break glass.” And it's brass knuckles with “tidy” on one and “data” on the other.

Nice. Let's see. So many great questions here, trying to get to everybody's. I see Jake, you asked—Jake Riley, you asked a question here in the chat.

Oh yeah, I know that there's other packages under the tidyverse, like lubridate was a separate package that you would have to load instead of tidyverse, but it's now included. I was curious how you pick which packages come along, and I'm hoping glue is next.

Glue is not next because you can already kind of get to it using `str_glue`, because that's what we import it through. Glue is a little bit of a tricky candidate because it was kind of designed to be—well, maybe. Yeah, I think glue, I don't know, glue just feels like too small to be, like, at this level, especially when you can get to like 95% of the functionality via `str_glue`.

So generally, I think, like, the tidyverse now is—I don't see much likelihood that membership is going to change in the next couple of years, just because lubridate—that's been a goal to get lubridate into the tidyverse for something like five years now. And finally, kind of all the various bits that we had to deprecate and fix in various places kind of felt mature enough we could pull the trigger on that. But for something else to be added to the tidyverse, we'd have to start work now and it would happen in a couple of years, and there's nothing on the table currently.

Ben asked a question. I think Ben maybe had to drop for another call, but I'll ask it. The question was, while I'm bought into developing open source packages to help deliver better processes, any advice to those of us doing that development in getting their company buy-in?

Again, it's like, you've got to give some benefit to the people using this. You've got to either remove pain or add pleasure in some way. Because if you can't do that and you're not someone's direct supervisor with a lot of direct power over them, it's hard to get people to change.

So I think to me a lot of it's like, the way I think about the tidyverse is like, how do we give people some sort of, like, quick wins so they can be motivated to do the stuff that are like slower wins, where they're going to have to learn more, like learn some new ideas or some new tools. So that you kind of build up some kind of equity with that person. Like, they've bought us some trust that you've helped them in the past and now they're willing to invest a little bit more time before they see the payoff. But in the early days, it's all about, like, delivering payoffs as quickly as possible.

And I think if you're doing, like, your company's first R package, the easy pain points are like, make themes for your company corporate style guide. Like, make a ggplot2 theme, make an R Markdown or Quarto theme, make a Shiny theme that people can just use to get something that's reasonably close to whatever your corporate style guide dictates. And that just feels like an easy win for people because it makes them look good inside the corporation and because you've put in all this hard work, it's like three seconds for them to type the right function name to get the right theme.

And then I think the other bit is, like, make it easy to get access to data. Like, set up some wrappers around DBI connections to the most important data sources, provide some conventions around authentication so that stuff just works, so that they're not struggling, like, what package do I need to install? Like, what's the password? Where's the path I need? Just give them a list of the top 10 most common data sources and people will love you by and large.

Thank you. Britney, I see your hand's raised. Do you want to jump in here next?

Yeah, I actually had a similar question to Ben and maybe try to phrase it a little differently. So when you are thinking about developing maybe that first package for your company or something of that nature, once you've identified the things that you think would be useful for people, do you have, like, a philosophy or a way in which you approach kind of putting things together?

Because I know one of the pain points is as you're developing you realize, “Oh, the way I did it originally doesn't quite work and I have to tear it down and kind of build it back up again.” So I don't know if you have lessons learned from developing so many packages that we can learn from.

Yeah, I think it's a tough one because I think, like, as a team we have got vastly better at dealing with deprecations and breakages. And I was reminded of this recently because I had to rebuild the first edition of *R for Data Science* and it just worked. Like, five years later all the code in that book still works, which is certainly not true, like, five years ago if you tried to do that with five years of code in the tidyverse, it wouldn't have worked.

And, you know, I think that's obviously great to have that, but it's also, like, a huge amount of extra work to do that. And we can kind of afford to spend that work because now we're a team of—at least my team is like six-plus full-time people who can spend our time thinking about this. Because I think when you're in an environment of scarcity, when you've only got so much time that you can take out of your everyday job to invest in writing a package, it's really tough to balance, like, how do I add new stuff versus making sure the old stuff continues to work?

So I don't have any great advice there. I think again some of it's about building up trust. So, like, give people some wins so that when you do inevitably break stuff, either accidentally or on purpose, you've got some kind of cushion so people aren't going to get really angry with you right away. They're going to be like, “Okay, well, you know, there's a little bit of suffering now, but this person saved me so much time that it's not so bad.”

But yeah, it's really hard and particularly as you're starting out, like, you're going to make mistakes. Like, that's inevitable. And you're going to do things that when you look back a year later you're like, “Why on earth did I do it that way?” And now you want to rip out the whole thing and write it from scratch. And I think that it feels horrible, but you have to remember, like, that's great because it means you've grown immensely as a programmer.

And certainly if you have my kind of mindset, you have to resist the temptation to rip things out and redo them as much as possible and just focus on making the next generation better rather than breaking what people already have. So I don't have any great answers there, but I think you've just got to think about those tensions of how do I keep my forward velocity while getting better as a programmer, while evolving over time, but also thinking about how do you make the things you did a long time ago better.

Thank you for that. I see there are a few questions that mention ChatGPT. One was from Ian. Ian said, “What is your opinion on how it will evolve the data scientist's role in an organization?”

I will caveat my remarks with, I would say 99% of my ChatGPT use is entirely frivolous. I use it to make things rhyme. I use it to make things sound like pirates. I use it to make things sound like Southern grandmas who use a lot of country folk sayings. I use it to make acrostics of people's names. I use it now with the finest person I work with. I submit requests exclusively in the form of office screenplays.

So I don't know, I think it's incredibly fun for stuff like that. When I have tried to use it for programming, it's been hit or miss. Sometimes it's great and sometimes it spits out something that looks totally plausible but is utterly wrong.

And it's hard for me to tell, is that ChatGPT today and in a year's time it's going to be much better, or is it going to be like self-driving cars where they're kind of always coming a year in the future and we never quite get there? Self-driving cars is something I think about a lot because I have a Tesla, and whenever I park it in the garage it thinks the random collection of tools hanging on the wall is a semi about to crash into us, and I'm like, it can't even handle this and people say we're going to have self-driving cars.

So I don't know, it's hard for me to say. I'd say overall I'm kind of a skeptic. I think it is going to be useful. In some ways it's going to be really useful when you're learning because you can take the things that are words in your head and spit them out and say, “How do I … the x-axis labels on a ggplot?” and you get something pretty reasonable, which makes it super useful for learning.

But at the same time, as you're learning, it's going to spit out stuff that looks totally plausible but is totally wrong, and you're in the worst possible situation to try and figure out what's going on. So, I don't know, we'll see. I think it's super exciting. I have a lot of fun with it, but I do not use it at all professionally yet.

It seems like there's a lot of people who think those are great use cases of it, the way you're using it. Let me go over here.

I will say, we had a company meeting recently, we had some customers come on, and I took their bios and just made ChatGPT make them rhyme, and the people were so impressed, so impressed. I'm like, I just made ChatGPT make it rhyme.

I see there's a lot of conversation beneath Yu's question. Yu, do you want to jump in here?

Hi.

Hi, Hadley. Nice to meet you. Big fan of your work. So, my question is, what's the implementation plan of R on cloud computing platforms? So, my team works in Azure, and using R there is very inconvenient at best.

So, previously, before we moved to Azure, the work of my team, I would say, 70% in R, 30% in Python. After moving to Azure, it quickly changed to 70% in Python, 30% in R. So, Python is just a very natural option for modeling and analysis there. So, does Posit have any plan to change this in the future?

Yeah, I mean, I don't know if change is quite the right phrase because I don't know if we have the power to do that, but certainly what we are trying to do is make R as easy as possible to use everywhere you can possibly use it. And I think thinking about, as more and more people move to cloud computing, how can we make it easy to get set up and get configured and make things just work is really important.

I know one example at the moment is we're working on a partnership with Databricks to make using R inside Databricks clusters much, much easier. It certainly seems like there's a lot of challenges getting things set up there that folks have kind of solved on the Python side, and no one has put the time into solving on the R side. So, I'm hoping that, as a company, we'll continue to invest in those opportunities, just make it easy to use for everyone.

Lisa, I see you had a question earlier on ggplot2. Do you want to jump in?

Sure. I think I asked two questions about ggplot2, but I think I'll go with the first one, which is sort of how do you feel about having so many people contributing to that package and all the add-ons that have come from it? Sort of any things that amazed you, and then on the opposite side, any sort of major frustrations?

Yeah, I mean, I think the thing that kind of blows my mind about ggplot2 is it's coming up to its 18th birthday fairly soon, so I'm sort of joking about that'll be time to emancipate it, and it's going to just have to survive by itself from now on. And realistically, I'm not that involved in the day-to-day management of ggplot2 anymore. That torch has kind of been passed to Thomas Pedersen.

I guess, I don't know, four years ago, I was sick of maintaining ggplot2. A long time ago, I was sick of maintaining it, I hired Thomas, and now Thomas is getting sick of maintaining it, so we've got to figure out what to do next.

But yeah, maintaining something that is so popular is both a blessing and a curse. It's incredible to know that literally millions of people have used it, and it's helped them make graphs and make their life easier, but it also is immensely challenging to make any changes because so many people rely on it now and are used to the defaults.

I don't know if I can quickly pull this up, but one thing I think about a little bit from time to time is just how many people—yeah, so the most popular page on the ggplot2 website is the `geom_bar` documentation, which 15,000 people have read in the last month. There are not many ways you can have more of an impact on people's lives than by looking at that page about bar charts and thinking, how can we make that better? But at the same time, those changes tend to be kind of small and incremental, so it's also fun to embark on completely new projects that no one uses, so you're free to do whatever you want.

And in some ways, I think the ecosystem of packages takes a combination of those strengths and those weaknesses because ggplot2 can stay the same and stable, whereas you can continue to build on top of it with these packages that fewer people use but are also much easier to change and flexible. So, I definitely have mixed feelings about this. It's awesome when people use my stuff, and that feels so good, but it's also like, oh, now I have to answer their questions, and I can't just change things willy-nilly, so I also do like working on things that no one uses. That's a different kind of fun.

Hadley, something that stood out in my mind that I've learned from you from the internal company calls is how you handle focus time and the way you manage your own time, and I thought it might be helpful just to chat a little bit about that and to share how you think about that.

Yeah, one funny anecdote, I gave a talk about this idea of focus time a couple of years ago, probably now, at the company, and I was like, I feel like the truest expression of my philosophy would be to say, no, I'm not going to give a talk about focus time because that's going to interrupt my work for the day. But I really try to create a lot of time for uninterrupted work because I think programming is fundamentally creative work, and finding the time to process and think things through is really important.

So, what I do currently is, every day, as I said, the first thing I do, I get up and write for a couple of hours or an hour at least. That's the time of the day where I am most productive, and so I want to spend it on the things that I think are most important, not the things that are necessarily most urgent.

And then I have a team, so I have to talk to them, and I have to talk to my colleagues at Posit, who of course I love talking to, but it means I can't do other work. So, my kind of compromise is I've blocked two days a week off on my calendar, Tuesdays and Thursdays, where I try really, really hard not to do meetings. Sometimes if there's a bigger meeting that has 15 people and it's impossible to find a time otherwise, I'll do it, but I'm generally pretty good about keeping those days clear so I can tackle bigger problems, and I think that's really important.

It's challenging because when you've got a big four-hour block of time, you still have to train yourself to resist the temptations of TikTok and Mastodon. Certainly, the temptation of Twitter has been totally removed from me these days, so I guess that's good. But certainly, you have to train yourself hard to stay focused on one thing and not give in to all of the other more fun distractions that you have around you. But giving yourself that space, I think, is really important.

Thank you so much. I know this hour always goes by very quickly, and there are so many great questions, so maybe I can collect those and share them with you at some point, Hadley, and we can think about how to answer them all. But another question I'd love to ask you is, are there any books you'd recommend to this audience here or resources you'd recommend that have been useful for you in your career?

Yeah, let me see if I can find the ones I like the most. I keep them around. This is one of the books that's kind of been inspiring, or has inspired, the tidyverse design book. It's called *A Pattern Language*. It's actually a book about architecture and how you design houses.

It's just a very thick book, but it's designed to be kind of skimmable. I think it's just fun and interesting to read about, and this system of describing all of these components at different levels of hierarchy and how you can join them together, I think, is very much connected to programming. I'll also say one reason I stopped reading physical books is I look at these books now and I'm like, oh my God, why is the font so small? But it's because I am becoming middle-aged and becoming increasingly short-sighted, which sucks.

I think that's the book I've been thinking about the most lately. Some of the other ones, I guess I've gotten rid of because I have limited book space, and I'm kind of like keeping these.

Also, this collection of fairly historical books—this is like from 1923—because there's just so much, when you kind of look back at what people were doing 100 years ago, I think it's really revealing that in many cases, the quality of visualizations has not improved that much. The quality of the best visualizations has not improved a huge amount in the last 100 years, but the ease of making them—now you can whip out 15 variations in ggplot in 15 minutes, whereas before you would have had to painstakingly draw them all out with pen and ink. So I think it's just sort of interesting to reflect on that a little bit and what's changed really in visualization in the last 100 years.

I know we're at the end here, but maybe one inspirational question to ask you: What's something that you're most excited about as you think about the tidyverse and Posit going forward?

I am legitimately really excited about us embracing Python more. I'm still not going to be using Python, but I went to a Python conference recently and talked to a bunch of people using Python, and I'm just excited about helping out all these Python-using data scientists because it just feels like Posit, it just works type stuff. There's just a huge scope there, and I'm excited to kind of help spread that Posit way of doing things, the Posit community, how we think about people, and try and spread that further in the world.

Thank you so much, Hadley. Is that our new slogan, “It just works”?

I think it should be. We're certainly not there everywhere, but I just think that's what the best experience you can deliver is: you just try something out and it works, and people stop remarking on that because it just works and they don't have to think about that.

And I will say I think some of the best packages that me and my team have created are almost invisible because they just make problems go away and you never need to think about them, you never need to know about them because that's just some pain you never need to experience. And then you can just listen to all the old farts cranking on about how terrible it was back in the day and how they had to trudge barefoot to school in three feet of snow and just listen to their stories and be happy you don't live in that environment anymore.

Thank you so much again for joining us today, Hadley, and thank you all so much for joining the hangout today and making the space what it is. Pretty impressive to have over 200 people on a Zoom call and not have to worry about what's happening, and thank you all for monitoring the space too.

If this was your first hangout, we would absolutely love to have you join us again. They happen every Thursday, same time, same place. I'll put the link again where you can just add it to your calendar. Next week we'll be joined by Mike Lopez, senior director of football data and analytics at the NFL, so he'll be our featured leader next week.

If you have any questions about it or want to reach out to me, feel free to connect on LinkedIn as well. Thank you all so much for joining today and have a great rest of the day, great rest of the week. Bye, everybody.

Thanks, Rachel. Thanks, everyone. Bye.
