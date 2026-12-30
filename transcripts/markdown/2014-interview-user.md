# Interview

That's how I got to actually know about R, is through the Hadleyverse, as people call it. You're probably most famous for ggplot2, if not dplyr. Of those packages, is there anything in particular that you're really particularly proud of?

That's a good question. I mean, I think, to me, the thing that gets me most excited is this sort of vision of how data analysis should be and how I can help people do data analysis where they don't have to fight the tools, it just naturally helps them solve the problems that they're interested in. That gets me really excited, and then it's just seeing what people do with it.

I love the ggplot2 mailing list. It's such a fantastic resource, and on Stack Overflow there's just so many people helping other people use the tools I've created. It's tremendously satisfying.

Internationally, I mean, when you go to Stack Overflow, it's incredible. I mean, it's a United Nations of people trying to analyze and understand data.

So on that point, though, you're opinionated. You have an opinion about how it is that the entire process should be managed. Where did you develop that opinion?

It's sort of really interesting. When I started my PhD at Iowa State, I taught a couple of R courses for a company, and they kind of provided a curriculum. Looking back, I looked back on those slides a few years ago, and it made me realize all of the bits that I thought were particularly frustrating and didn't have any nice underlying theory were things I ended up working on.

And the other thing that was really influential is at Iowa State, my assistantship for my PhD was doing consulting, so I'd help PhD students with their statistics problems. So I sort of had, you know, two or three different small statistics problems every week.

And that just made me realize how much of the problem of doing statistics is not the statistics itself. It's getting the data in, getting it in the right form, visualizing it so you get some idea, and then the final model is often the easiest part of the process.

Yeah, no, when I'm programming in R, that's one thing I noticed, is that 90% of the code is getting the data to the point where I can do something useful with it. A lot of what you're doing with your modules and with your code I almost see as a domain-specific language for different facets of the data process.

It's kind of funny to me. You almost seem to use R as a runtime environment upon which to build your domain-specific language. Is that a conscious decision?

Yeah, very much so. I think one of the things I like about R is because it is such a great host environment for domain-specific languages. And I think there's a lot of data analysis that you can tackle with a domain-specific language or an algebra or a grammar, where you think about what are the component pieces and how do you join them together.

And I really like this approach to solving problems where you have very, very simple building blocks. You have a way of combining them together, and then each piece is easy to understand by itself, but you can join them together into something very complex and flexible that allows you to solve a lot of problems.

But equally, you don't want to try and solve every problem. If you try and solve every problem, then the domain-specific language doesn't really help you because it's just as complex.

Yeah, exactly.

And so equally, I think something that makes, you know, dplyr and reshape or tidyr and ggplot successful is because I can capture the most common 80% of tasks, but for the other 20% you can do anything. You know, you're in a programming language. There's thousands of other packages you can use, and that makes it possible because I can rely on thousands of other people's work to handle this kind of massive long tail. And I just sort of try and focus on what are the most common problems that the vast majority of people using R experience.

Okay, that makes sense. One of the things that I think is interesting you just said is that R is specifically a great environment for hosting domain-specific languages. You're writing a fantastic book right now, *The Advanced R Programming*. I mean, it's clearly an advanced book. It's not an introduction.

And in it you tackle the—I don't remember the term—the non-standard evaluation. You know, coming from a traditional computer background, computer science background, non-standard evaluation was a great surprise to me. You use it a great deal, so that's probably one of the features that you would point to as one of your favorite features of R. Can you talk to me about what are some aspects of R that set it apart? What are your favorite bits?

I mean, I think it's interesting that it is an extremely flexible language. And if you're a programmer coming from another language and you can take an object, an S3 object, and you can change it to an arbitrary class, you're like, you know, that's horrible. It's wrong.

But the way I sort of think of it is like, you know, many programming languages kind of provide contracts, right? These are the things you can do, these are the things you can't do. And in many programming languages that's kind of like a legal contract. It spells out explicitly what you can and you cannot do. And the things you can't do, there's no way you can do them.

That's oftentimes seen as a feature of the language.

Yes, exactly. Whereas R, it's more like a contract between friends. You know, you really shouldn't do this, but if you really want to, you know, you can go ahead and do it anyway. So there's a lot of things that are not great programming practice, and you don't want to do them 95% of the time, but the 5% of the time that you need them, it's really, really useful.

And I think there's a lot of parallels between R and C++. C++ is an incredibly powerful programming language. You can do, you know, all sorts of crazy and dangerous and bad things with it, and people use that as a reason not to use it.

But you can also write, you know, C++ code that's relatively simple and understandable, and you just keep the crazy magic constrained to a well-defined area. Then you can take advantage of the simplicity 95% of the time, but you can still always escape the constraints and do what you really want to the other 5% of the time.

So ggplot2 is this fantastic tool that allows for visualization. You recently started talking a great deal about ggvis. Can you explain to me sort of the cognitive model and the evolution in your understanding of visualization that has taken you from ggplot to ggvis?

So I think there's kind of one general trend, and that is everything is moving to the web. Anything that can move to the web will move to the web. And generally, when you look at cross-platform graphics rendering systems, there's so much work going on in browsers and making them fast and competing. If you want to do cross-platform interactive graphics, it's so clear that the browser is where you want to be.

And I've worked on other projects in the past, like GGobi and our package for cranvas, which, you know, worked at quite a low level with the graphics system on the computer. Those are incredibly, incredibly fast, but the challenge is getting everything compiling on every possible system so that you can easily use it on your computer.

And certainly that kind of stuff is great for special purpose where you're willing to invest time in getting the software up and running. But, you know, from my perspective, if you can't download a package from CRAN and start using it right away, then that's too hard for most people.

And so those sort of intersections—the web graphics are not necessarily fast, although they're getting faster all the time, but they're so much easier to distribute. And with, you know, the integration of ggvis and Shiny and the ability to host the arbitrary visualizations that use arbitrary R code.

So somewhere a server has to be running R, but most people can just look at it from their web browser. They can use it on their iPad, their iPhone, whatever, and they can just use that visualization without having to understand or care about what's in the backend.

So I believe your title is Chief Scientist at RStudio. It's a pretty cool-sounding title. RStudio is pushing sort of this move to the web to a degree. What's your job like at RStudio as the Chief Scientist, and does it basically involve this entire motion towards the web?

To some extent. I mean, my position at RStudio is kind of a research and development position. I sort of think of my job as to make R more awesome. I don't have any responsibility to sell RStudio or to make RStudio better, but, you know, obviously the better R is, the more people use R, the more people use RStudio, the more people use our commercial products.

I think as a company we're definitely so heavily invested in the web. I mean, one thing that you don't notice with the RStudio IDE is that it's all HTML and JavaScript and CSS. And that's why you can use RStudio Server remotely and you just connect through a web browser and it looks exactly the same as when you use the IDE. And that's because the local IDE is basically just a bundled web browser that uses the RStudio web application.

And I think that that's really cool, and that gives us a lot of capability to embed arbitrary web components inside the IDE, and we've started to see that with the viewer pane. I just saw some nice integration, very beta stuff, in terms of displaying R Markdown documents in the pane so you can see them alongside the document you're editing. You know, because it's just a web browser, you can stick arbitrary HTML anywhere in the RStudio IDE. And I think we've only just started to explore what that means.

So that's a pretty smart architectural decision. There's so much money and effort going into hardware-accelerated canvases and all of these technologies, you know, faster DOM, that you guys are just going to be able to piggyback on that.

So if your position is a research and development position, that gives you some leeway to think about bigger pictures. What are the bigger-picture challenges that you think you're going to be working on in the next couple of years?

So I think in the short term it's just getting this pipeline of data analysis, from loading your data, tidying your data, visualizing it, manipulating your data and visualizing your data, and just making sure every piece fits together, has a consistent interface, is fast. You know, one of the things that's had a profound impact on my development of tools is Rcpp and being able to write C++ code that's really fast. And just getting that pipeline from raw data to a visualization absolutely solid is something that in the short term I'm working on heavily.

I think in the longer term, I mean, the one thing that the Hadleyverse doesn't really tackle at all at the moment is modeling. And there's obviously a huge amount of really great modeling software in R, implementing every model you can possibly imagine, but to me there's still a lot that the model-building process—that iteration where you fit a model, you plot it somehow, you look at the residuals, you look at predictions and then use that to inform the next visualization—that currently feels kind of clunky to me. And at some point I'd like to think about how can we build better tools for that.

And then I think generally the other shift is sort of looking at big data. And my sort of impression of where the field is going is that by and large most data scientists will not have to worry about that. What will happen is you will buy some kind of analytics database which will be like a cluster of computers, they have shared memory. The main interface to it is SQL, but also embedded in that database will be a number of the most common and most important modeling tools.

So R is and always will be an unparalleled environment for exploratory analysis of your data, but it's fundamentally all about in-memory data. And I think that's right. And there's a lot of things you can do with in-memory data you can't do with out-of-memory data. You can never get that really fluid exploration.

So I think broader there's this iteration between you getting some subset of the data, whether it's an aggregate or a sample or a summary, into R. You do some exploration, then you want to talk to the system that has all of the data and ask it to do something more sophisticated. Maybe it's going to fit linear models or random forests or support vector machines or something, and then get the result of those, pull them back into R, introspect them, use that to inform the next step, and so on and so on.

And so, you know, there's some baby steps in that direction with dplyr, which can talk to databases and translate your R expressions into SQL so that you don't have this big cognitive cost of switching languages, which is really, really painful. You know, not because R and SQL are so different, but because they're so similar except there's a few really frustrating differences.

Right, it would almost be better if they genuinely were different.

Yes, yes, definitely.

So the first time I was exposed to R was during my wife's doctoral dissertation. She actually taught what I think was one of the first classes using RStudio at the university level two months after RStudio was released. She taught a doctoral statistics class.

And when I saw R, coming from 30 years of computer programming, I was genuinely horrified. It was like, there's no dynamic memory allocation, there's no—it didn't fit. And one of the things that was hard for me to understand was that computer programming isn't necessarily software engineering. And it was only once I actually began to understand this entire interactive method, this idea of a loaded environment with memory, with data, and the programmer, the data scientist actually actively working in the REPL loop, that I saw the value of R.

So it sounds like you believe that that's going to be how data scientists continue working in the future, in this sort of interactive exploratory method.

Yeah, absolutely, yeah. I mean, I think R is really interesting because there's sort of a tension between R as an environment for interactive data analysis, where basically you want to be able to iterate as quickly as possible. It can sort of do some magic to guess what you want. If it guesses wrong, you know, you find out right away because you're always looking at your data.

But then there's also R as a programming language, where you want everything to be explicit, you want things to fail right away, to never guess. If something doesn't match up quite right, it should say, “I don't know what's going on, I'm not going to try and fix it for you, I'm going to throw an error.” And I found thinking about that tension really helpful. Some functions are designed to be used interactively, some functions are designed to be used by other programmers, and you want to do things a little bit differently in those two environments.

But the majority of people using R are not programmers, or at least they don't self-identify as programmers, even though they are doing programming and scripting. And I think generally we're going to see a lot more of that. Programming is such an incredibly important skill for almost anyone in any facet of life, regardless of whether you want to be a historian or you want to be a scientist or, you know, whatever. You need to have these computing tools that allow you to explore data or explore your domain without having to have this hardcore programming background, without having to understand memory allocation, how computers work on a fundamental level.

And I think to me the combination of computing and data is transformative. It's a really powerful motivation to learn computing. And in my experience it's so much fun to teach a course about computing where you basically start with visualization. You just throw people in the deep end, like, “This is how you can create plots,” and it's so motivating because now you can take a data set and start to understand what's going on.

What you're saying really resonates with me. I have a 13-year-old son who has been exposed to me as a programmer the whole time, and he's never shown really any interest because it looks boring when you're in `vi` writing some Perl code. That's not going to motivate a 13-year-old.

Something happened when I shifted from that kind of programming to more data scientist-style programming, that suddenly my son would come up to me and ask me questions. He would point at things, and what really shocked me is that every once in a while he would bring an insight that I genuinely had overlooked. You know, so there's something to what you're saying about this idea that this exploratory programming, this exploratory paradigm, is going to be transformative. Do you think the tools are there? Where are we on the evolution?

I think we're still in fairly early days. You know, I mean, R has a 30-year history, basically. There's a lot of mistakes that have been made that cannot be unmade. The challenge, though, is there's only bad solutions.

Like, if you start afresh, if you start with a new programming language like Julia, which is clearly a fantastic programming language—for programmers, it's amazing. But none of the packages you need to do data analysis are there. And it takes a long time for a new language to catch up like that. And I think Julia is, you know, doing really well at building a community around that.

So that's one choice, is to kind of start afresh, and then you have to start from scratch, which is both good and bad. On the other hand, more what I'm doing is like, how far can we push R? How far can we take it? It's a terribly flexible language. You know, how can we help people use the good parts of it and avoid the bad parts?

And I think we've seen a similar evolution with JavaScript. Like, there's this famous book by Douglas Crockford, *JavaScript: The Good Parts*. You can take a programming language that people think is horrible and awful, and you can scope out the nice part of it and teach people to do that and use that and effectively kind of create a new style of programming in that language.

JavaScript was considered a toy, and I'm relatively new to the R community, but R was considered the domain of pure academics. So I think that, yeah, the parallel is really there.

I want to talk for a second about API design and software design. So I sat in your dplyr talk yesterday, and one of the things that struck me is that dplyr is completely written in C++, is that correct?

Mostly.

So it was interesting because, from a software engineering standpoint, you're now flipping things upside down a little, and you're calling into R as an API, and you've built your own mini runtime for dplyr. Are you having to fight R for that? Is it—

It's not too bad. I mean, I think that's the interesting thing about domain-specific languages. Like, once you've kind of embedded them and you have some—not that there's a terribly formal specification, but there's some specification of what that language is—then it's much easier to convert that to multiple different backends.

And, you know, dplyr, if you're working with a data frame, that's all C++ code that Romain François has written. If you're working with a database, then it's translated to SQL. But that ability, because you've got this language that is limited in scope, it's much easier to translate that to efficient C++ code or to SQL than to say, we'll take all of R and make that efficient. That's a big challenge.

So a lot of what you do is you build abstractions, as far as I can tell. That seems to be a lot of what you do. So one of the critiques of abstractions is that all abstractions are leaky.

So for dplyr in particular, we spoke yesterday about `arrange`. `arrange` does not take into account the locale ordering inside of R. And I actually was thinking about it last night, and I thought I could take some dplyr code and sorting a data frame would sort one way, but if my backend was a database and that database had its own locale settings, the `arrange` would actually come back different.

So I'm curious, as a software engineer, as a software developer, you have some tools and methods that you're using to sort of manage these leaky abstractions. Can you talk to me a little bit about what does your environment look like? What tools do you use to manage these abstractions and just to manage your regular workflow as a developer?

That's a possibly difficult question to answer, but certainly my everyday tools are easy to answer. I mean, that's RStudio, which honestly I've only really started using seriously in the last 18 months. That's certainly—

What did you use before then?

I used Sublime Text, too, and the terminal, and just copying and pasting stuff between them.

Okay, the old-fashioned way?

Yep. And it certainly helps having the ear of RStudio developers when there's features that I would really like in RStudio. But I mean, RStudio projects have been incredibly useful for me, and I often have, you know, four or five RStudio projects running simultaneously.

I think unit testing has been really important for me. Once I get to the point where I don't really understand how things work anymore, it's really nice to have unit tests so we don't accidentally break things.

You know, I also do spend quite a lot of time just thinking about the way things should work and writing up little examples of code and the output, how it should work, and sort of thinking through all the combinations. And, you know, that's mostly on the computer now, but I will still sometimes sketch things out on pen and paper. That's just easier.

Do you use knitr?

Yes. For that, I guess that's another big change, is that all my vignettes are now in R Markdown. In fact, I don't think I ever wrote a Sweave vignette, but I've now written at least 15 R Markdown vignettes of various sizes. I just find R Markdown so much easier to write in because you don't have to worry—again, it's like this constraint: I can't worry about all this fancy formatting, so I don't. That's the beauty of R Markdown.

Markdown is a domain-specific language. It's the same exact thing. They've winnowed down the things you have to worry about.

You mentioned unit testing. So some programming languages have a glorious culture of unit testing and a history. I don't believe R does. I could be wrong. Can you sort of explain to me how you approach unit testing in R?

So I think there's a useful parallel between exploratory data analysis and confirmatory data analysis. So exploratory, you sort of don't have an a priori question necessarily, or the question's really vague, and you try a lot of things out and they fail. Whereas confirmatory data analysis, you have a hypothesis in mind, you've collected the data for that, and now you're going to run a test that you knew in advance you were going to do.

And I think there's a similar role in programming. A lot of the programming I do is exploratory. I don't know how the code should work or how the API should feel. And unit testing is basically hopeless for that because it forces you into a set API, and then making changes to that is really hard.

So I kind of think of unit testing as like confirmatory data analysis. So when you know what the result should be a priori, then it's really useful to write a test first because, in an automated way, you can check it out, check that it works.

And I think generally, the way I think of unit testing is that, you know, when you write a function, you test it. You try it out with some different inputs. You don't just write a function and then you're like, well, I did it correctly. You try it out with a few different inputs.

And to me, all unit testing is, is making that process formal and automated so you can run it and automatically see whether the results are correct or not. And so the goal of the testthat package, for example, is to make that shift from informal to formal testing as painless as possible.

What was the package again?

testthat.

testthat. I'm unfamiliar with the testthat package.

It's basically a unit testing package for R.

Okay.

So, you know, in some programming languages this discipline of test-driven development is very popular. I think that's great if you know what you're going to do, but I don't think that's a great fit most of the time for data analysis or writing data analysis tools because you don't know in advance what the right answer is. That's why it's analysis.

Yeah, and so I like unit testing. It's clearly really important for programming. It seems like maybe there could be some role for unit testing in data analysis too, in terms of, like, it seems like it would be nice to be able to make explicit your expectations of the data so that if those expectations are violated, you find out straight away. I know there's a package called testthat that came out of the rOpenSci hackathon earlier in the year that sort of provides some ways, I think, to make assertions about what you expect your data to look like and how it should behave, and then if those expectations are violated, you find out about it right away.

Cool. So R is a programming language. R is an entire business community. R is also a people community. Do you have any feeling for what the R people community needs to do in order to grow and change?

Yeah, I mean, I think it's interesting how the R people community has changed because I think, like, for a long time R-help was the main way that R users got together online. But certainly the conventions of R-help were not that friendly to newcomers.

I was warned to stay away from R-help when I started my journey. I was explicitly told, “You're better off not going to R-help right now.”

So I think Stack Overflow has become a great resource, although I think there's a little bit of the same thing going on. Like, very early on Stack Overflow was extremely friendly, but now there's a lot of conventions, and it just gets frustrating when you see the same question asked over and over and over again and it seems like the people asking the question have made no effort to find out what the answer is themselves.

You'd think there'd be some sort of machine learning model that could find that previous question.

Yeah, it turns out I think that's a really hard problem, though, because people express the—and I think that's something that takes a while. Becoming an expert programmer, in many ways, part of that is recognizing when two problems that seem quite different are actually the same problem. And certainly, like, I sometimes look at questions and I'm like, it's so obvious to me that this is exactly the same as this other question, even though there are three important details that are different.

So it's sort of hard on Stack Overflow: what's the generality of a question, and when do you say one question is a duplicate of another? I think that's a hard question to answer.

But certainly, like Stack Overflow, I think the R meetups—that's a fantastic thing that's only happened relatively recently. Now if you live in a big city, and even a lot of smaller cities, there's somewhere you can go and hang out with like-minded people and hear about R courses.

We have a fantastic R meetup culture here in Los Angeles. That's really been a lot of what's fostered my development as an R programmer.

So you said some really neat things about becoming an expert programmer. So if you could go back in time, right, and either give yourself some advice early on in your career as not just a developer, but a developer focused in this space, is there any particular advice that you'd like to synthesize either to a young you or to somebody watching this video online who is interested in becoming a data scientist, interested in programming in R, and you want to give them a leg up, a little step forward? What is a bit of advice that they should take?

So I think the main thing is to understand the value of frustration. Like when you're learning something new, you are going to be frustrated early on. And that's actually really important. Like, if you want to get physically fit, right, you have to push yourself. Your body is going to say, “I'm way too tired to do this now.” And you have to train yourself to push past that a little bit further. And every day you push yourself a little bit more, then you get fitter.

And I think frustration is like the equivalent for your brain. Like when you're trying something that's mentally hard, you get frustrated and you have to recognize that that frustration is actually a good sign. It means you're pushing your limits. And so it's really natural. And if you're not getting frustrated, I think that's a bad sign. That means you're not pushing yourself hard enough.

So I think that's the biggest piece of advice I would give, is that you have to expect to be frustrated, and that's a good thing. It's obviously painful, but it's something that everyone experiences. I have had countless hours of frustration with R and just banging my head against the wall, and that happens to everyone. But if you keep doing that, if you keep working at it, over time you get better and you become fluent and you become an expert.

Easy growth is not necessarily valuable growth, right? So absolutely, frustration is the metric you should measure to a great degree. Is there anything that I didn't ask you that you'd like to say?

That's a good question. I don't think so. I mean, I guess I'd like to express—one of the things that I find most satisfying about my job is hearing from other people about how they're using R and my tools to do stuff. And I absolutely love coming to useR! and talking to people and finding out all sorts of crazy things that they're using R for, and this interview. I really enjoyed this interview. Thank you very much.

Thank you very much. It's been a real pleasure.

Thanks. Cheers.
