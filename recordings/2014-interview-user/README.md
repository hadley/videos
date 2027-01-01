# Interview

## A vision for data analysis tools

**Interviewer:** That's how I got to know about R, through the Hadleyverse, as people call it. You're probably most famous for ggplot2, if not dplyr. Of those packages, is there anything in particular that you're particularly proud of?

**Hadley:** That's a good question. I think, to me, the thing that gets me most excited is this vision of how data analysis should be and how I can help people do data analysis where they don't have to fight the tools; it naturally helps them solve the problems that they're interested in. That gets me really excited, and then it's seeing what people do with it.

I love the ggplot2 mailing list. It's such a fantastic resource, and on Stack Overflow there are so many people helping other people use the tools I've created. It's tremendously satisfying.

**Interviewer:** Internationally, when you go to Stack Overflow, it's incredible. It's a United Nations of people trying to analyze and understand data.

![The man in green gestures toward the man in a blue checked shirt as they sit facing each other on a terrace.](images/00068.jpg)

## How teaching and consulting shaped the tools

**Interviewer:** On that point, though, you're opinionated. You have an opinion about how it is that the entire process should be managed. Where did you develop that opinion?

**Hadley:** It's really interesting. When I started my PhD at Iowa State, I taught a couple of R courses for a company, and they provided a curriculum. I looked back on those slides a few years ago, and it made me realize all of the bits that I thought were particularly frustrating and didn't have any nice underlying theory were things I ended up working on.

The other thing that was really influential is at Iowa State, my assistantship for my PhD was doing consulting, so I'd help PhD students with their statistics problems. I had two or three different small statistics problems every week.

![The man in the blue checked shirt speaks while seated outdoors, with trees behind him.](images/00116.jpg)

That made me realize how much of the problem of doing statistics is not the statistics itself. It's getting the data in, getting it in the right form, visualizing it so you get some idea, and then the final model is often the easiest part of the process.

## R as a host for domain-specific languages

**Interviewer:** Yeah, no, when I'm programming in R, that's one thing I noticed: 90% of the code is getting the data to the point where I can do something useful with it. A lot of what you're doing with your modules and with your code I almost see as a domain-specific language for different facets of the data process.

It's kind of funny to me. You almost seem to use R as a runtime environment upon which to build your domain-specific language. Is that a conscious decision?

**Hadley:** Yeah, very much so. I think one of the things I like about R is that it is such a great host environment for domain-specific languages. I think there's a lot of data analysis that you can tackle with a domain-specific language or an algebra or a grammar, where you think about what are the component pieces and how do you join them together.

I really like this approach to solving problems where you have very simple building blocks. You have a way of combining them together, and then each piece is easy to understand by itself, but you can join them together into something very complex and flexible that allows you to solve a lot of problems.

But equally, you don't want to try and solve every problem. If you try and solve every problem, then the domain-specific language doesn't really help you because it's just as complex.

![The man in the blue checked shirt gestures with both hands while the man in green listens.](images/00218.jpg)

**Interviewer:** Yeah, exactly.

**Hadley:** Equally, I think something that makes dplyr and reshape or tidyr and ggplot successful is that I can capture the most common 80% of tasks, but for the other 20% you can do anything. You're in a programming language. There are thousands of other packages you can use, and that makes it possible because I can rely on thousands of other people's work to handle this massive long tail. I try and focus on what are the most common problems that the vast majority of people using R experience.

## R’s flexibility and programming contracts

**Interviewer:** That makes sense. One of the things that I think is interesting you just said is that R is specifically a great environment for hosting domain-specific languages. You're writing a fantastic book right now, *The Advanced R Programming*. It's clearly an advanced book. It's not an introduction.

In it you tackle non-standard evaluation. Coming from a computer science background, non-standard evaluation was a great surprise to me. You use it a great deal, so that's probably one of the features that you would point to as one of your favorite features of R. Can you talk to me about what are some aspects of R that set it apart? What are your favorite bits?

**Hadley:** I think it's interesting that it is an extremely flexible language. If you're a programmer coming from another language and you can take an object, an S3 object, and you can change it to an arbitrary class, you're like, that's horrible. It's wrong.

![The man in the blue checked shirt gestures with one hand as he speaks.](images/00319.jpg)

But the way I think of it is, many programming languages provide contracts: these are the things you can do, these are the things you can't do. In many programming languages that's like a legal contract. It spells out explicitly what you can and you cannot do. The things you can't do, there's no way you can do them.

**Interviewer:** That's oftentimes seen as a feature of the language.

**Hadley:** Yes, exactly. Whereas R, it's more like a contract between friends. You really shouldn't do this, but if you really want to, you can go ahead and do it anyway. There's a lot of things that are not great programming practice, and you don't want to do them 95% of the time, but the 5% of the time that you need them, it's really useful.

I think there's a lot of parallels between R and C++. C++ is an incredibly powerful programming language. You can do all sorts of crazy and dangerous and bad things with it, and people use that as a reason not to use it.

But you can also write C++ code that's relatively simple and understandable, and you keep the crazy magic constrained to a well-defined area. Then you can take advantage of the simplicity 95% of the time, but you can still always escape the constraints and do what you really want to the other 5% of the time.

## From ggplot2 to web-based graphics with ggvis

**Interviewer:** ggplot2 is this fantastic tool that allows for visualization. You recently started talking a great deal about ggvis. Can you explain to me the cognitive model and the evolution in your understanding of visualization that has taken you from ggplot to ggvis?

**Hadley:** I think there's one general trend, and that is everything is moving to the web. Anything that can move to the web will move to the web. Generally, when you look at cross-platform graphics rendering systems, there's so much work going on in browsers and making them fast and competing. If you want to do cross-platform interactive graphics, it's so clear that the browser is where you want to be.

I've worked on other projects in the past, like GGobi and our package for cranvas, which worked at quite a low level with the graphics system on the computer. Those are incredibly fast, but the challenge is getting everything compiling on every possible system so that you can easily use it on your computer.

Certainly that kind of stuff is great for special purpose where you're willing to invest time in getting the software up and running. But from my perspective, if you can't download a package from CRAN and start using it right away, then that's too hard for most people.

Those intersections—the web graphics are not necessarily fast, although they're getting faster all the time, but they're so much easier to distribute. And with the integration of ggvis and Shiny and the ability to host the arbitrary visualizations that use arbitrary R code.

![Two men sit outdoors; the man in the blue checked shirt gestures as the other listens.](images/00515.jpg)

Somewhere a server has to be running R, but most people can look at it from their web browser. They can use it on their iPad, their iPhone, whatever, and they can use that visualization without having to understand or care about what's in the backend.

## Making R more awesome at RStudio

**Interviewer:** I believe your title is Chief Scientist at RStudio. It's a pretty cool-sounding title. RStudio is pushing this move to the web to a degree. What's your job like at RStudio as the Chief Scientist, and does it involve this entire motion towards the web?

**Hadley:** To some extent. My position at RStudio is a research and development position. I think of my job as to make R more awesome. I don't have any responsibility to sell RStudio or to make RStudio better, but obviously the better R is, the more people use R, the more people use RStudio, the more people use our commercial products.

I think as a company we're definitely so heavily invested in the web. One thing that you don't notice with the RStudio IDE is that it's all HTML and JavaScript and CSS. That's why you can use RStudio Server remotely and you connect through a web browser and it looks exactly the same as when you use the IDE. That's because the local IDE is a bundled web browser that uses the RStudio web application.

![A close-up shows the speaker in the blue checked shirt seated outdoors.](images/00601.jpg)

I think that that's really cool, and that gives us a lot of capability to embed arbitrary web components inside the IDE, and we've started to see that with the viewer pane. I saw some nice integration, very beta stuff, in terms of displaying R Markdown documents in the pane so you can see them alongside the document you're editing. Because it's a web browser, you can stick arbitrary HTML anywhere in the RStudio IDE. I think we've only just started to explore what that means.

**Interviewer:** That's a pretty smart architectural decision. There's so much money and effort going into hardware-accelerated canvases and all of these technologies, faster DOM, that you guys are going to be able to piggyback on that.

## Building a consistent data analysis pipeline

**Interviewer:** If your position is a research and development position, that gives you some leeway to think about bigger pictures. What are the bigger-picture challenges that you think you're going to be working on in the next couple of years?

![The man in green gestures toward the speaker, who sits listening.](images/00660.jpg)

**Hadley:** I think in the short term it's getting this pipeline of data analysis, from loading your data, tidying your data, visualizing it, manipulating your data and visualizing your data, and making sure every piece fits together, has a consistent interface, is fast. One of the things that's had a profound impact on my development of tools is Rcpp and being able to write C++ code that's really fast. Getting that pipeline from raw data to a visualization absolutely solid is something that in the short term I'm working on heavily.

I think in the longer term, the one thing that the Hadleyverse doesn't really tackle at all at the moment is modeling. There's obviously a huge amount of really great modeling software in R, implementing every model you can possibly imagine, but to me there's still a lot that the model-building process—that iteration where you fit a model, you plot it somehow, you look at the residuals, you look at predictions and then use that to inform the next visualization—currently feels kind of clunky to me. At some point I'd like to think about how can we build better tools for that.

## Exploring big data with R and databases

**Hadley:** Then I think generally the other shift is looking at big data. My impression of where the field is going is that by and large most data scientists will not have to worry about that. What will happen is you will buy some kind of analytics database which will be like a cluster of computers; they have shared memory. The main interface to it is SQL, but also embedded in that database will be a number of the most common and most important modeling tools.

R is and always will be an unparalleled environment for exploratory analysis of your data, but it's fundamentally all about in-memory data. I think that's right. There are a lot of things you can do with in-memory data you can't do with out-of-memory data. You can never get that really fluid exploration.

I think broader there's this iteration between you getting some subset of the data, whether it's an aggregate or a sample or a summary, into R. You do some exploration, then you want to talk to the system that has all of the data and ask it to do something more sophisticated. Maybe it's going to fit linear models or random forests or support vector machines or something, and then get the result of those, pull them back into R, introspect them, use that to inform the next step, and so on and so on.

There are some baby steps in that direction with dplyr, which can talk to databases and translate your R expressions into SQL so that you don't have this big cognitive cost of switching languages, which is really painful. Not because R and SQL are so different, but because they're so similar except there's a few really frustrating differences.

![The speaker in the blue checked shirt gestures with both hands while seated outdoors.](images/00851.jpg)

**Interviewer:** Right, it would almost be better if they genuinely were different.

**Hadley:** Yes, definitely.

## Interactive data analysis and programming in R

**Interviewer:** The first time I was exposed to R was during my wife's doctoral dissertation. She taught what I think was one of the first classes using RStudio at the university level two months after RStudio was released. She taught a doctoral statistics class.

When I saw R, coming from 30 years of computer programming, I was genuinely horrified. It was like, there's no dynamic memory allocation; it didn't fit. One of the things that was hard for me to understand was that computer programming isn't necessarily software engineering. It was only once I began to understand this entire interactive method, this idea of a loaded environment with memory, with data, and the programmer, the data scientist actively working in the REPL loop, that I saw the value of R.

![Two men sit facing each other outdoors. The man in a green shirt gestures as the man in a blue checked shirt listens.](images/00905.jpg)

It sounds like you believe that that's going to be how data scientists continue working in the future, in this sort of interactive exploratory method.

**Hadley:** Yeah, absolutely. I think R is really interesting because there's a tension between R as an environment for interactive data analysis, where you want to be able to iterate as quickly as possible. It can do some magic to guess what you want. If it guesses wrong, you find out right away because you're always looking at your data.

But then there's also R as a programming language, where you want everything to be explicit, you want things to fail right away, to never guess. If something doesn't match up quite right, it should say, “I don't know what's going on, I'm not going to try and fix it for you, I'm going to throw an error.” I found thinking about that tension really helpful. Some functions are designed to be used interactively, some functions are designed to be used by other programmers, and you want to do things a little bit differently in those two environments.

But the majority of people using R are not programmers, or at least they don't self-identify as programmers, even though they are doing programming and scripting. I think generally we're going to see a lot more of that. Programming is such an incredibly important skill for almost anyone in any facet of life, regardless of whether you want to be a historian or you want to be a scientist or whatever. You need to have these computing tools that allow you to explore data or explore your domain without having to have this hardcore programming background, without having to understand memory allocation, how computers work on a fundamental level.

I think to me the combination of computing and data is transformative. It's a really powerful motivation to learn computing. In my experience it's so much fun to teach a course about computing where you start with visualization. You throw people in the deep end, like, “This is how you can create plots,” and it's so motivating because now you can take a data set and start to understand what's going on.

## Pushing R and its good parts

**Interviewer:** What you're saying really resonates with me. I have a 13-year-old son who has been exposed to me as a programmer the whole time, and he's never shown really any interest because it looks boring when you're in `vi` writing some Perl code. That's not going to motivate a 13-year-old.

Something happened when I shifted from that kind of programming to more data scientist-style programming, that suddenly my son would come up to me and ask me questions. He would point at things, and what really shocked me is that every once in a while he would bring an insight that I genuinely had overlooked. There's something to what you're saying about this idea that this exploratory programming, this exploratory paradigm, is going to be transformative. Do you think the tools are there? Where are we on the evolution?

**Hadley:** I think we're still in fairly early days. R has a 30-year history. There's a lot of mistakes that have been made that cannot be unmade. The challenge, though, is there's only bad solutions.

If you start afresh, if you start with a new programming language like Julia, which is clearly a fantastic programming language—for programmers, it's amazing. But none of the packages you need to do data analysis are there. It takes a long time for a new language to catch up like that. I think Julia is doing really well at building a community around that.

![The man in the blue checked shirt gestures while the man in green watches him.](images/01136.jpg)

That's one choice, to start afresh, and then you have to start from scratch, which is both good and bad. On the other hand, more what I'm doing is like, how far can we push R? How far can we take it? It's a terribly flexible language. How can we help people use the good parts of it and avoid the bad parts?

I think we've seen a similar evolution with JavaScript. There's this famous book by Douglas Crockford, *JavaScript: The Good Parts*. You can take a programming language that people think is horrible and awful, and you can scope out the nice part of it and teach people to do that and use that and effectively create a new style of programming in that language.

**Interviewer:** JavaScript was considered a toy, and I'm relatively new to the R community, but R was considered the domain of pure academics. I think the parallel is there.

## Dplyr’s C++ and SQL backends

**Interviewer:** I want to talk for a second about API design and software design. I sat in your dplyr talk yesterday, and one of the things that struck me is that dplyr is completely written in C++. Is that correct?

**Hadley:** Mostly.

**Interviewer:** It was interesting because, from a software engineering standpoint, you're now flipping things upside down a little, and you're calling into R as an API, and you've built your own mini runtime for dplyr. Are you having to fight R for that?

**Hadley:** It's not too bad. I think that's the interesting thing about domain-specific languages. Once you've embedded them and you have some—not that there's a terribly formal specification, but there's some specification of what that language is—then it's much easier to convert that to multiple different backends.

With dplyr, if you're working with a data frame, that's all C++ code that Romain François has written. If you're working with a database, then it's translated to SQL. Because you've got this language that is limited in scope, it's much easier to translate that to efficient C++ code or to SQL than to say, we'll take all of R and make that efficient. That's a big challenge.

![A closer view shows the man in the blue checked shirt speaking with both hands raised.](images/01279.jpg)

## Managing abstractions and the developer workflow

**Interviewer:** A lot of what you do is you build abstractions, as far as I can tell. That seems to be a lot of what you do. One of the critiques of abstractions is that all abstractions are leaky.

For dplyr in particular, we spoke yesterday about `arrange`. `arrange` does not take into account the locale ordering inside of R. I was thinking about it last night, and I thought I could take some dplyr code and sorting a data frame would sort one way, but if my backend was a database and that database had its own locale settings, the `arrange` would come back different.

I'm curious, as a software engineer, as a software developer, you have some tools and methods that you're using to manage these leaky abstractions. Can you talk to me about what your environment looks like? What tools do you use to manage these abstractions and to manage your regular workflow as a developer?

**Hadley:** That's a possibly difficult question to answer, but certainly my everyday tools are easy to answer. That's RStudio, which honestly I've only started using seriously in the last 18 months.

**Interviewer:** What did you use before then?

**Hadley:** I used Sublime Text, too, and the terminal, and copying and pasting stuff between them.

**Interviewer:** The old-fashioned way?

**Hadley:** Yep. It certainly helps having the ear of RStudio developers when there's features that I would like in RStudio. But RStudio projects have been incredibly useful for me, and I often have four or five RStudio projects running simultaneously.

I think unit testing has been really important for me. Once I get to the point where I don't really understand how things work anymore, it's nice to have unit tests so we don't accidentally break things.

I also do spend quite a lot of time thinking about the way things should work and writing up little examples of code and the output, how it should work, and thinking through all the combinations. That's mostly on the computer now, but I will still sometimes sketch things out on pen and paper. That's easier.

**Interviewer:** Do you use knitr?

**Hadley:** Yes. I guess that's another big change: all my vignettes are now in R Markdown. In fact, I don't think I ever wrote a Sweave vignette, but I've now written at least 15 R Markdown vignettes of various sizes. I find R Markdown so much easier to write in because you don't have to worry—again, it's like this constraint: I can't worry about all this fancy formatting, so I don't. That's the beauty of R Markdown.

![The two men are seated outdoors; the man in blue gestures as the man in green listens.](images/01456.jpg)

**Interviewer:** Markdown is a domain-specific language. It's the same exact thing. They've winnowed down the things you have to worry about.

## Unit testing exploratory code with testthat

**Interviewer:** You mentioned unit testing. Some programming languages have a glorious culture of unit testing and a history. I don't believe R does. I could be wrong. Can you explain to me how you approach unit testing in R?

**Hadley:** I think there's a useful parallel between exploratory data analysis and confirmatory data analysis. Exploratory, you don't have an a priori question necessarily, or the question's really vague, and you try a lot of things out and they fail. Whereas confirmatory data analysis, you have a hypothesis in mind, you've collected the data for that, and now you're going to run a test that you knew in advance you were going to do.

I think there's a similar role in programming. A lot of the programming I do is exploratory. I don't know how the code should work or how the API should feel. Unit testing is hopeless for that because it forces you into a set API, and then making changes to that is really hard.

I think of unit testing as like confirmatory data analysis. When you know what the result should be a priori, then it's really useful to write a test first because, in an automated way, you can check it out, check that it works.

I think generally, the way I think of unit testing is that when you write a function, you test it. You try it out with some different inputs. You don't just write a function and then you're like, well, I did it correctly. You try it out with a few different inputs.

To me, all unit testing is, is making that process formal and automated so you can run it and automatically see whether the results are correct or not. The goal of the testthat package, for example, is to make that shift from informal to formal testing as painless as possible.

**Interviewer:** What was the package again?

![A man in a blue checked shirt sits on an outdoor patio, facing another person who is mostly out of frame.](images/01583.jpg)

**Hadley:** testthat.

**Interviewer:** testthat. I'm unfamiliar with the testthat package.

**Hadley:** It's a unit testing package for R.

**Interviewer:** Okay.

**Hadley:** In some programming languages this discipline of test-driven development is very popular. I think that's great if you know what you're going to do, but I don't think that's a great fit most of the time for data analysis or writing data analysis tools because you don't know in advance what the right answer is. That's why it's analysis.

I like unit testing. It's clearly really important for programming. It seems like maybe there could be some role for unit testing in data analysis too, in terms of, it seems like it would be nice to be able to make explicit your expectations of the data so that if those expectations are violated, you find out straight away. I know there's a package called testthat that came out of the rOpenSci hackathon earlier in the year that provides some ways, I think, to make assertions about what you expect your data to look like and how it should behave, and then if those expectations are violated, you find out about it right away.

## The R community and support for newcomers

**Interviewer:** Cool. R is a programming language. R is an entire business community. R is also a people community. Do you have any feeling for what the R people community needs to do in order to grow and change?

**Hadley:** I think it's interesting how the R people community has changed because I think, for a long time, R-help was the main way that R users got together online. But certainly the conventions of R-help were not that friendly to newcomers.

**Interviewer:** I was warned to stay away from R-help when I started my journey. I was explicitly told, “You're better off not going to R-help right now.”

**Hadley:** I think Stack Overflow has become a great resource, although I think there's a little bit of the same thing going on. Very early on, Stack Overflow was extremely friendly, but now there's a lot of conventions, and it gets frustrating when you see the same question asked over and over and over again and it seems like the people asking the question have made no effort to find out what the answer is themselves.

**Interviewer:** You'd think there'd be some sort of machine learning model that could find that previous question.

**Hadley:** It turns out I think that's a really hard problem, though. I think that's something that takes a while. Becoming an expert programmer, in many ways, part of that is recognizing when two problems that seem quite different are actually the same problem. I sometimes look at questions and I'm like, it's so obvious to me that this is exactly the same as this other question, even though there are three important details that are different.

It's hard on Stack Overflow: what's the generality of a question, and when do you say one question is a duplicate of another? I think that's a hard question to answer.

But certainly, like Stack Overflow, I think the R meetups—that's a fantastic thing that's only happened relatively recently. Now if you live in a big city, and even a lot of smaller cities, there's somewhere you can go and hang out with like-minded people and hear about R courses.

![The two men sit facing each other outdoors. The man in the blue checked shirt gestures while the other listens.](images/01785.jpg)

**Interviewer:** We have a fantastic R meetup culture here in Los Angeles. That's really been a lot of what's fostered my development as an R programmer.

## The value of frustration when learning

**Interviewer:** You said some really neat things about becoming an expert programmer. If you could go back in time and give yourself some advice early on in your career as not just a developer, but a developer focused in this space, is there any particular advice that you'd like to synthesize either to a young you or to somebody watching this video online who is interested in becoming a data scientist, interested in programming in R, and you want to give them a leg up, a little step forward? What is a bit of advice that they should take?

**Hadley:** I think the main thing is to understand the value of frustration. When you're learning something new, you are going to be frustrated early on. That's really important. If you want to get physically fit, you have to push yourself. Your body is going to say, “I'm way too tired to do this now.” You have to train yourself to push past that a little bit further. Every day you push yourself a little bit more, then you get fitter.

I think frustration is like the equivalent for your brain. When you're trying something that's mentally hard, you get frustrated and you have to recognize that that frustration is a good sign. It means you're pushing your limits. It's really natural. If you're not getting frustrated, I think that's a bad sign. That means you're not pushing yourself hard enough.

I think that's the biggest piece of advice I would give, is that you have to expect to be frustrated, and that's a good thing. It's obviously painful, but it's something that everyone experiences. I have had countless hours of frustration with R and banging my head against the wall, and that happens to everyone. But if you keep doing that, if you keep working at it, over time you get better and you become fluent and you become an expert.

**Interviewer:** Easy growth is not necessarily valuable growth, right? Absolutely, frustration is the metric you should measure to a great degree. Is there anything that I didn't ask you that you'd like to say?

**Hadley:** That's a good question. I don't think so. I guess one of the things that I find most satisfying about my job is hearing from other people about how they're using R and my tools to do stuff. I absolutely love coming to useR! and talking to people and finding out all sorts of crazy things that they're using R for, and this interview. I really enjoyed this interview. Thank you very much.

**Interviewer:** Thank you very much. It's been a real pleasure.

**Hadley:** Thanks. Cheers.

![On a black background, the words “A” and “PRODUCTION” and an ampersand are visible among partial letters.](images/01976.jpg)
