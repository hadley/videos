# Journey through the tidyverse: a conversation

**Vinicius:** I'll start by thanking you for scheduling some time for us. I would like to thank our attendees, our students, the INSPER Data members, and our professor of data analysis at INSPER, Paulo Marques, who was a major influence for us at our student club.

I'd like to start talking about INSPER Data and ask my dear friend Gustavo, who was a founder of this student club, to explain to you what we do here.

**Gustavo:** INSPER Data is a student group from INSPER which is focused on data science. It was founded in 2020, and it is a place where students can develop their programming skills and apply them to topics such as economics, business, law, etc.

In the past two years, the student group helped over 40 people to study the effectiveness of education-related NGOs, to develop solutions for companies such as the Stone Group and Mottu, and to publish papers on the effects of COVID in regions with different income in the state of São Paulo. INSPER Data's journey started with the study of your work, Mr. Wickham. It continues to support us with tools that make complex analysis and data wrangling an accessible process to many of us. For that reason, we are very happy to have you here.

**Interviewer:** For those in the audience who are not familiar with data science and the guys behind the tools we use, Hadley Wickham is the chief scientist at RStudio Incorporated today and adjunct professor of statistics at the University of Auckland, Stanford, and Rice University. Correct me, Hadley, if I get anything wrong. He's the author of many books related to R, including that which we know, *R for Data Science*. I think it's the O'Reilly collection.

He has developed a widely used set of R libraries known collectively as the tidyverse. I think the main ones being ggplot2 and dplyr that we use almost every day. In 2006, he was awarded the John Chambers Award for Statistical Computing for his work and was named a fellow of the American Statistical Association in 2015.

He was also awarded the 2019 International President's Award of Statistical Societies for his influential work, and I'm quoting here, “in statistical computing, visualization, graphics, and data analysis, including making statistical thinking and computing accessible to a large audience.” I think we are included in that large audience.

## RStudio’s open source teams and business model

**Interviewer:** Without further ado, I would like to ask you, Mr. Wickham: here at INSPER, a lot of students use RStudio on a daily basis. Please tell us about your role and work at RStudio and the long-term mission of the company.

**Hadley:** Thanks for the intro. I'm the chief scientist, and I don't know what that title means because I don't think I do any science, but I oversee the open source teams at RStudio.

![Wickham appears on camera in front of a bookcase, wearing earbuds.](images/00227.jpg)

Those are the tidyverse team, who's responsible for not only the tidyverse but also the packages we use to develop the tidyverse. The tidymodels team, who are developing modeling packages that work in the tidy data and tidy API framework. The R Markdown and Quarto teams, which I co-run with JJ Allaire. The Shiny team, which Joe Cheng runs. And then the MLverse team that works on things like Spark and torch and Keras and various other tools for connecting R to other important platforms.

**Interviewer:** A little follow-up question on this matter. How does it work, this relation with the open source and a private team working with code? How does that work?

**Hadley:** Pretty much everyone on the open source side is exclusively open source. We only develop open source code. There are also teams that are on the hybrid, like the IDE team. Some of that team produces the open source IDE, but they also work on our commercial product, RStudio Workbench, which makes it easy to run not just RStudio in your organization, but also Jupyter Notebooks and VS Code. That's a hybrid team.

Then there are also teams that are 100% commercial, working on commercial products like RStudio Connect and RStudio Package Manager. By and large, most people either work on open source or commercial products, but there are a few people on the IDE team who do a little bit of both.

I think generally our goal as a company is to make as much open source as we possibly can and then find the bits that big companies find particularly valuable and then make the big companies who have lots of money pay lots of money for those features so we can make the rest of it free to the world.

**Interviewer:** I think, Paulo, we can move to the questions that the students sent.

## First experiences with programming

**Paulo:** During this talk, remember members of the audience can send their questions to the hosts using the chat button. Hadley, thank you very much for accepting our invitation. This first question was asked by one of the students. He's asking about recollections of your first experiences with computer programming.

**Hadley:** I started programming probably when I was around 15. My dad worked with computers a lot. We had computers at home, and I remember him having one of the first laptop computers which you could put on your lap. It was giant and heavy and hard to move around and had a one-color screen. I always had those at home when I was a kid.

![The interview remains on Wickham, seated in front of the same bookcase.](images/00422.jpg)

I guess when I was around 15, I started to get interested in databases, and I used Microsoft Access and got interested in making databases and writing a little bit of Visual Basic code for those. That was my first job when I was in high school, writing documentation for databases. Then a little bit later, I started developing databases on my own as a part-time job. I started with Microsoft Access and Visual Basic.

A little bit later, I got into the web and learned PHP, which is a language for developing web applications, and that was my part-time job during university. That's when I started to learn about R and got into that.

## From data wrangling problems to the tidyverse

**Interviewer:** The second question is about the development of the tidyverse libraries. We know the tidyverse libraries are strongly grounded on the abstraction described in three of your academic papers. I guess the question is about your personal journey from the identification of those key unifying data analysis principles and the subsequent development of the tidyverse libraries over the years.

**Hadley:** I think a lot of these ideas predate the idea of the tidyverse. I realized we need a name to wrap up the ideas, but most of the development happened before the idea of the tidyverse existed.

The thing that I think drove a lot of my work, and to some extent still drives my work, was when I was a PhD student, instead of having a research assistantship or a teaching assistantship where I helped with research or teaching, I had a consulting assistantship. My job was to help PhD students from other departments analyze their data.

That was eye-opening to me because in all of my statistics courses, we focused on statistical modeling and how do you find the right model for the data. When I started to work with these people, I was like, that's not the first problem. The first problem is how do I get this data into R and out of whatever crazy format they've stored it in, into something that I can work with and can feed into the model.

It felt like the modeling part was easy. Once I've got the data into the right format, the modeling was easy. But no one in statistics seemed to be thinking about or talking about this problem of getting the data in the right format. That's what led to the reshape package, which eventually became reshape2 and tidyr and the ideas of tidy data.

But there's still Excel spreadsheets from that time that other people provided to me that I vividly remember blowing my mind. Like, why would anyone ever store data like this? Which is another failing of statistics education. No one was teaching PhD students how to collect data and how to organize it in a way that was useful for analysis. That set the scene for so much of my work afterwards.

**Interviewer:** Was it well received at the time? Because you're talking that it was quite a new field of study. How did people perceive it at the time?

**Hadley:** It was interesting because I think practitioners understood how useful it was. As a PhD student at the time and then an assistant professor, it was much more difficult to publish this stuff in statistics journals because there were no formulas, I'm not proving anything.

![Wickham speaks to the camera from his room; no slides or other visual materials are shown.](images/00686.jpg)

It was very gratifying to find there's hundreds of thousands of people with these same problems struggling to find a good answer and that my tools could help them do that. In some ways, leaving academia for RStudio was a reflection of the challenges of trying to publish this applied work and get credit for it.

It's definitely nice being at RStudio and everyone understands the work I do and why it's important, as opposed to being in a statistics department, where that was a story I needed to tell people about why this stuff was useful, and they were not necessarily fully on board with it.

## How R communities grow

**Interviewer:** Still on this question, I think I would like to ask you, why do you think that RStudio has an appeal, especially with the biology community? As I see in the forums, it feels like the biology guys love RStudio more than the other fields. Why do you think that happened?

**Hadley:** I don't know. I think it's hard to explain why some fields use some technologies and other fields use different ones. I think some of it is maybe the technologies are a particularly good fit for the problem, but I think there's also a lot of it that's luck and founder effects. It is surprising how much influence sometimes the right person, one person talking about their experiences and saying why they found it to be useful, can have on a community.

I don't know. There's other communities—political science uses R a bunch—and it's hard. I think a lot of it is random chance. Some of it's professors and some of it's PhD students or postdocs who are excited, and then they make their professors use it or encourage them to change or slowly chip away, like, let's try and make this problem easier.

![Wickham remains on camera in front of the bookcase, with framed pictures on the wall beside him.](images/00831.jpg)

Most people don't care about what programming language they're using to do statistics. They want their life to be easier and to get the results that they want to get as quickly as possible. I feel like quite a few people in the community understand that, and it's not just about making some cool package; it's also about making good documentation, providing a nice website, helping people realize why this is going to save them time.

I think R Markdown and now Quarto is a huge part of that. Being able to create documents that combine your writing, your code, and the results of that code is incredibly compelling.

**Interviewer:** The community created around R, RStudio, and the tidyverse was really crucial, right?

**Hadley:** Yeah, absolutely. The community—it's funny, when I started using R, the community did not have a good reputation. It was all around the R-help mailing list: if you asked a dumb question, some famous professor would call you out on it.

But now I think it's transformed over time with Stack Overflow and Twitter into this positive community where, by and large, everyone's trying to help everyone get better. Everyone understands that data science is hard, programming is hard; we don't need to make it even harder by being mean to one another.

## Bridging R and Python

**Interviewer:** Any follow-ups? Another question sent by one of the students. I guess this one is inevitable. How do you see the relation between R and Python as data analysis tools? Is there room for cooperation between developers of both languages?

**Hadley:** Yeah, I think so. In RStudio, our commercial products are increasingly supporting both R and Python. Our RStudio commercial products aren't written in R anyway; they're written in other languages like Go and JavaScript. There, we want to make sure teams of data scientists can do their jobs as easily as possible.

I think our vision originally was, let's help teams of R data scientists do their jobs as easily as possible. But there's relatively few teams that are 100% R; there's lots of teams that are a mix of R and Python, and our vision has grown to include those teams as well. In the long run, we'd like to be able to say even if your team is 100% Python, RStudio has useful tools for you as well. I think we're a little ways away from that yet, but we're heading in that direction.

Open source, it's harder for me to see how that's going to change, but we definitely have more and more initiatives that are treating R and Python equally. A good example of that is Quarto, which you may have heard about or not, but it's the successor to R Markdown. You could always use Python in R Markdown for some time, but even the name R Markdown suggests that R is going to be easier than Python. Quarto is a modern reimagining of all of this tooling that puts R and Python and JavaScript on equal footing, and I think is one of the things that we're doing to build bridges between the communities.

![Hadley appears on camera in front of a bookshelf; no Quarto interface is shown.](images/01065.jpg)

There's lots of other great tools. Another RStudio thing is reticulate, which makes it easy to call Python code from within R. On the other side, there's a community project called rpy2, which lets you call R code from Python.

Lots of modern tools now have the same computational backend, written in C or C++ or some other high-performance language. That's how most of the modern machine learning platforms like Torch or Keras work. You express your ideas in some high-level language like R or Python, and it gets compiled down into some efficient low-level language. I think we're going to see more and more work there, more and more collaboration.

## Safe stats, guardrails and reproducibility

**Interviewer:** What do we have here? This is a little polemic. This is another question sent by one of the students. He says, “We live in an era of almost universal availability of open source implementations of an incredible range of sophisticated statistical and machine learning models and algorithms. What can be done by the R community to mitigate the risk of people making bad decisions when using these tools without proper understanding of the underlying concepts?”

**Hadley:** This is a challenging one. I wrote a while ago a lighthearted paper about this that talks about, I think in particular, a lot of statisticians preach statistical abstinence. Like, you shouldn't do statistics unless you're in a long-term committed relationship with a statistician because otherwise you're going to hurt yourself.

![Hadley speaks to the camera from the same room, wearing earbuds.](images/01186.jpg)

**Interviewer:** Statistical abstinence—

**Hadley:** Yeah, right. It works as well as abstinence does as a practice in general life. I think to me it's more about, how do we help people practice safe stats? How do we build up the guardrails that point people generally in the right direction, and how do we develop that into our tooling?

I think one way that the tidymodels team has done this, which I think is really important, is forcing you to consider how you're going to split up your data into training and test sets very early on in your analysis. How do you make sure that you don't end up overfitting your models so they do really well on that specific data set you have but don't generalize very well?

I think we've known for a long time that that's good practice, to make sure you reserve some of your data that you're not fitting your models to, that you're not using in that initial analysis. But making sure that you're almost forced to start there by the way you have to interact with the rest of the package.

I think it's thinking about things like that: how do we help people make good decisions by default while still giving them the freedom to explore and do things that maybe don't make sense in general but might make sense for your particular problem? Then generally, I think giving people more knowledge and more skills and better tools, that's always better than the opposite of trying to shut them down and only allow professionals or experts to do it.

**Interviewer:** When I hear about this, I don't know if it's a good idea or not, but to almost have a link to someone explaining the models in the documentation. If you want to use a random forest regression, if you look at the documentation, you can see what's a random forest and where you can use it.

**Hadley:** Some of that is surprisingly hard to do because you need to really understand. You can learn how to use random forests in 15 minutes, but to understand how they really work and what the edge cases are of all these techniques can be quite tough.

I think there are also some general tools for creating visualizations of the model that help you understand what the model is doing without having to learn about how all of the mathematics behind it works. I think also thinking about how you monitor models, how you get feedback about whether they're doing well or not, is important and a pretty active area of research still as well.

**Interviewer:** I think also R Markdown has a role in this because it encourages people to document their analysis, not just the code, and to talk about what they're exactly doing and their choices.

**Hadley:** Reproducibility is so key as well. Being able to publish, “Here is exactly how I got to these findings,” is so valuable for that iteration: other people look at your code and are critical of it or give you some critique so that you can go back and make it better.

But I think it’s not just doing this one-off analysis; it’s about engaging with the community, showing what you’ve done, getting feedback, making it better. You don’t have to be perfect in the first go-round. You’re connected to this community of people who are both supportive and willing to alert you to the problems so that you can make the whole thing better.

I think that’s the idea of the whole journal publishing process and getting external reviewers to look at it and criticize it. Sometimes that works really well, and sometimes it does not.

**Interviewer:** Recently it’s becoming mandatory to do everything in a reproducible way in many areas of science.

**Hadley:** Yeah, there have been so many instances of silly mistakes that could have been caught by making the code available to everyone, and I think that culture of openness is spreading throughout science.

**Interviewer:** Holding the raw data also, right?

**Hadley:** Yeah, absolutely.

## Contributing to R and the tidyverse

**Interviewer:** Another question for the students: “I’m not a programming wizard. How can I effectively contribute to the development of R and the tidyverse?”

**Hadley:** I think there are lots of ways. One way is to find bugs and get good at reporting them. I think one of the skills that’s related to programming but a little bit independent is the art of creating a good reprex, or reproducible example: how can you find the smallest nugget of code that demonstrates the problem, where if you removed a single line of that code you wouldn’t still see the problem?

I think that is so valuable, and you can do that with problems that you discover. A lot of the time, the process of creating that reprex, that reproducible example, can help figure out, maybe that’s not a bug; maybe you were thinking about it slightly incorrectly. But once you’ve got that reprex, it’s so much easier for me and other developers to go in and figure out what’s gone wrong.

You can do that with your own bugs. You can also look at issues that other people have filed, that maybe they’ve got 80 lines of code, and you can take that and play around with it yourself and see if you can make it smaller.

That’s not easy when you’re not necessarily familiar with how the package works, but that can be a great learning experience because you can do a lot by trial and error. There’s this big, long, complicated expression: if I replace it with a constant, do I still see the problem? If you do, then you’ve simplified one thing, and you’re going to keep iteratively working on it like that.

Another way that can be useful, and that gives you practice with the workflow of contributing to packages on GitHub, is to find documentation problems. If you notice a typo in the documentation, do a pull request to fix it, even if it’s a single letter or it’s a missing comma or a missing full stop. Obviously that’s a small contribution, but it helps you build up those skills, and a good pull request only takes a minute or two for someone on the team to look over and approve. It’s a small change, but it’s a small cost for us, and it starts to build up some of those GitHub skills.

Then I think if you want to contribute, it’s a matter of looking for packages that are a little simpler and easier to understand. dplyr and ggplot2 are big, old packages that even I have difficulty understanding, and it takes me a while to figure out why things are going wrong. A lot of the code exists not because it’s the best way to do things now, but because that’s the way we did things 10 years ago and it’s too hard to change now.

I think if you want to contribute, stay away from these really big, complicated packages. Look for the newer, smaller, well-contained packages, read through the code, and then hopefully you can start to think about where you might contribute improvements.

![Hadley is seated in front of the bookshelf; no code or packages are displayed.](images/01738.jpg)

**Interviewer:** Any follow-ups, Gustavo, Vinicius?

## Functional programming with purrr

**Interviewer:** This is a super technical question. You’ve put a lot of effort into the development of functional programming tools like the purrr—I don’t know, is it “pur” or “purr”?—library.

**Hadley:** `purrr`.

**Interviewer:** Purr. What are your expectations about the role of functional programming ideas in the future development of data analysis?

**Hadley:** Technically, the purrr package, you should roll your r, but I cannot, as in New Zealand English there’s no r sound in it, so I cannot roll my r’s. If you can roll your r’s, you can purr when you’re saying it.

I think, I don’t know, it’s funny: over time purrr waxes and wanes in my personal popularity. It’s such a general tool, and then often over time, some of the bits where we found it to be useful as a general tool, we developed specialized tools that do better.

Two examples come to mind. purrr is great if, say, you have a directory full of CSV files and you want to read every single one of them. But that’s such a useful task, we started to build that into our file-reading functions so that most of them, you can not just give a single file name, but you can give a vector of file names to read them all in at once.

That was something that was useful for purrr, still easy to do in purrr, but now you don’t have to learn purrr in order to do that.

**Interviewer:** Yeah, exactly.

**Hadley:** Another example was what we call data rectangling: when you have data that’s a tree structure, which might be because you’ve got XML or JSON or YAML files, and you want to get it into a data frame. purrr was great because it’s all about iterating on these individual elements, working your way out to the leaves of the tree that have the information.

Again, that was so useful we started to build more functions for that into tidyr, so that these `unnest_longer()` and `unnest_wider()` functions now can do all sorts of specialized tasks for solving the same problems you could with a general tool, purrr.

Currently it’s hard for me to say what is some concrete data science activity that you need purrr for. But I still believe it’s really useful. I think it’s mostly useful when you start to get away from these things that everyone is doing, to these things that are very specific to your analysis.

purrr gives you this very general, concise, and expressive toolkit for saying, do this thing a bunch of times to these different data frames or lists or vectors or files or whatever. There’s nothing you can do with purrr that you can’t do with a `for` loop. Behind the scenes, purrr is writing and executing `for` loops for you.

But once you get the key ideas behind purrr, instead of having to write five lines of `for` loop code, you might be able to express it in a single line with one call to the right purrr function.

That, I think, increases your speed, your velocity as a programmer, because often I think we are still limited by your typing speed, by the ability to get ideas out of your head and into the computer. purrr gives you a bunch of flexible tools for doing that.

**Interviewer:** It also opens the possibility for parallelization without the user having to control any finer details, right?

**Hadley:** Yeah, there's also this cool package called furrr, which is like purrr plus the future package. There, all you do is, instead of calling the purrr function, you call the corresponding future function, and it will do the computation across all of the cores in your computer. You don't have to do anything except change that one name.

**Interviewer:** Also, in terms of teaching, I remember your cupcake talk about functional programming using purrr. But how realistic is it for us to expect that the average programmer will learn how to use these tools? Why is it so hard for beginners? What can you do to make it easier for beginners?

**Hadley:** I don't know. Part of the reason that we've worked on these other tools, like readr and tidyr, is that it does seem like this functional programming is harder than some of the other concepts to learn. What we've tried to do is make it so you can teach it later and later in the data science course.

I think a lot of the challenge is not necessarily the functional programming, but this idea of functions. You're going from something like some concrete calculation on variables that you can see, concrete things in front of you, to this more abstract notion of, whatever comes into this function, I'm going to do some calculation with it.

I think moving up this ladder of abstraction, in general, tends to be tough for people because you're not just solving one problem in front of you; you're thinking about, how do I solve this imaginary set of future problems? That can be, I think, a tough transition for many people, which again is why we've tried to make it possible to do as much data science as you can without having to cross that chasm.

**Interviewer:** Any follow-ups, Gustavo, Vinicius?

Yes, I have, in this matter. I think that I am one of the students as inspired data that didn't get that far on the tidyverse as functional programming and purrr. I got the idea by your explanation and the questions made by Paulo, but to get my head around it, it's like you make a routine of functions of things you want to apply in a database and you make that automatic. Can you explain what is functional programming for us?

**Hadley:** Yeah, that's it. I think it's like performing some action on a bunch of different inputs, which is what you do in a `for` loop. In a `for` loop, everything's very explicit: you're like, here I'm going to take the first element of this vector, and I'm going to call this function, and I'm going to save the results into this output vector. Then I'm going to take the second element and apply this function to it and save the results here.

The thing that's nice about `for` loops is everything is spelled out in front of you. What functional programming does is wrap all of those details up in some function that has a seven-letter name that is moderately cryptic at first. That's definitely hard to get your head around because it's this abstraction: you're taking away this very concrete “do this, do this, do this, do this, do this, do this” of a `for` loop and putting it into this machinery that's now happening behind the scenes.

**Interviewer:** It's like the `def` in Python where you define a function and you came with the variables after.

**Hadley:** Yeah, and then about calling that function repeatedly, automatically, on every variable in your data set or every file in a directory. But again, I think functional programming is useful. It's not something that's essential; I think it's an incremental improvement. It'll help you express ideas a little bit faster.

I think once you get the ideas in your head, it helps you think about things a little bit faster, but ultimately it does not allow you to do anything you couldn't do before. It doesn't matter if you don't get it the first time or the second time, but maybe you'll get it the third time or the fourth time you use it, and then eventually it sticks. Or maybe it never does and you—

![Hadley speaks on camera; the screen shows no code or presentation slides.](images/02302.jpg)

**Interviewer:** It's also a little bit about elegant code, right, in a sense, I guess.

**Hadley:** Yeah. Much tighter code.

Yeah, and elegance, I think, is something that is useful. Even elegance is not quite the right—it's like when you're writing. If you're writing for a technical audience, you can use specific words that mean exactly what you're trying to express that only your audience will understand. If you're writing for a wider audience, you can't use those words because they don't know the scientific jargon, and you're going to have to spell it out in more detail.

I think that's what purrr gives you: this language for expressing ideas. It allows you to express them much more compactly or elegantly, but only people who know that language are going to be able to understand what you're doing.

## Practicing data analysis with data that interests you

**Interviewer:** A reminder for people in the audience: please, if you have any questions, send it using the chat button. We have a more general question here for Hadley. A student asks, what's your general advice for young people interested in statistics, data analysis, and programming?

**Hadley:** I think, I guess, practice. Try and find opportunities to practice what you're learning, and I think the best way to do that is to find data that you are personally interested in or data about you and practice your skills on that.

I have quite a few little projects where I try and scrape websites that I like or try and get data from data sources that interest me, and then that teaches you there's some challenges of getting the data in the first place. Some of the skills are learning how to effectively—what keywords do you Google for? Trying a bunch of different Google queries to try and find the data that you're interested in in a convenient form.

Some of it's learning tools like rvest or other tools for web scraping, so getting a bunch of web pages and extracting the data from that, or maybe the data's in an API and learning a little bit about APIs to get the data from there. Then once you've got the data, because it's something you're already interested in or it's about you, you've got a bunch of questions already, and you can practice using dplyr or ggplot2 or whatever skills to answer these questions.

![Hadley speaks on camera from a room with bookshelves behind him.](images/02462.jpg)

The other thing that's related is the TidyTuesday program, which every week they post a data set and people experiment with it and play around with it and show off what they've done on Twitter. It's a nice way to get exposed to a bunch of different data sets, try out some techniques you might not be familiar with, and then see what other people have done. I think, at least for me, one of the ways that I learned the most ggplot2 was looking at Twitter, looking at the code and, oh, that looks nice, what did they do?

**Interviewer:** I think it's also important to—sorry, go, Vinicius.

**Vinicius:** I think we have to quote here David Robinson with his channel that I absolutely love, and I think you know him, Hadley, or have seen his videos, but he makes TidyTuesday, I think is the name, and he goes through making several analyses, and I think that's very helpful to watch and learn. He's very efficient in writing the code.

**Interviewer:** I can't resist but ask a final technical question. At some point you guys decided to move away from C++ in some of the libraries. How was that decision, the impacts? At first people were a little scared that dplyr would not be as fast as it is, but that's not the case, right? It's still super fast, and can you talk a little about that decision of moving away from C++?

**Hadley:** I don't know if I'd say we've moved away from C++ that much. Some of our newer stuff has been written in C instead of C++, not because in general C is better than C++, but for those particular domains it was easier to use C.

We have moved away from the Rcpp package a little bit towards this newer cpp11 package. Rcpp has been around for well over 10 years now, and C++ has changed a lot in that time. The cpp11 package allows us to take advantage of some of the newer C++ features and solves a few annoying bugs that would have been difficult to fix without breaking Rcpp.

I've written less C++ lately, but I think that that's me, not a general reflection on the team.

## The future of data analysis on laptops

**Interviewer:** We have one question from the audience here. He's asking what you believe will be the most important changes in the way data scientists interact with data in the next decade?

**Hadley:** I don't know if this is probably a little sooner than the next decade, but I think the tools for dealing with large data sets that still fit on disk on your laptop are going to get much better. I think this is a combination of most people now having laptops that have four cores or eight cores, a bunch of memory and a bunch of disk space, maybe using a solid-state disk, which is much faster than all the older hard drives. I think the tools haven't quite caught up to that yet.

I think we're starting to see with tools like Arrow and DuckDB that it's totally feasible to be interactively exploring gigabytes of data on your laptop. You don't need a super powerful central server or a big database server. Your laptop has the power to analyze those data sets if you can effectively harness it.

![Hadley remains on camera; no data or software is shown.](images/02738.jpg)

I think there's also some interesting things happening with Apple's latest laptops in terms of integrating the memory that the CPU and the GPU use, which makes it easier to do computations on the CPU that the CPU is well suited to and operations on the GPU that the GPU is well suited for. Certainly, currently there's lots of special applications where the GPU is much better, but for general data analysis I don't think it's had much impact, partly because all your data lives in the CPU memory. If you want to do anything with it on the GPU, you've got to copy all of that data across, and the cost of copying it ends up dominating the performance benefits you get otherwise. But if this trend of unified memory across the CPU and GPU continues, it seems like that's going to be interesting, that it's going to unlock even more performance of your personal computer.

I don't know, making predictions about the future is always very dangerous, but I think that's going to be the case. Otherwise, I think SQL is still going to remain really important. I think R and Python will continue to grow. Maybe we'll start to see some other new languages; maybe Julia will start to increase in popularity where we see a decent number of data scientists using it.

Maybe some other language will come along, but 10 years I think is a relatively short time in terms of computing in some ways, and relatively long. I don't know, my perspective has changed now. I think ggplot2 is like 15 years old, which is crazy to me, and it's had bigger changes in its lifetime, but it's still fundamentally the same thing. It's not like things reshape and reshape.

I think there's going to be always little tweaks in the way we access data and express what we're trying to do, but I don't know, I don't feel like there's any real big changes on the horizon except maybe for this continued ability for your laptops to do really big data analysis.

**Paul:** Go, Vinicius.

## dbplyr, rectangular data and Excel

**Vinicius:** Thanks, Paul. I think I have a question, out of curiosity: what is your favorite package and even what is your favorite function in the tidyverse?

**Hadley:** I think my favorite package is dbplyr, which takes your dplyr code and translates it to SQL. I think it's my favorite because it still surprises me that it works and that it is useful. Obviously, most R code, there's no way you convert it to SQL; it's too far. But it turns out so much of the code that you do when you're doing data manipulation, with filtering or creating new variables, you can express in any programming language without that much difference.

![Hadley speaks to the camera from the same room.](images/02951.jpg)

I love dbplyr because it works, and the idea of this in general. I think the idea of dplyr backends is one of my better ideas because it's helped dplyr both grow today but also continue to grow in the future. This idea of separating out how you describe the operations from how you perform them means that the way you use dplyr can stay the same even as the underlying computation engine radically changes, whether it's dplyr's own C++ code, whether it's translating it to SQL or it's using data.table or dtplyr, whether it's spreading the computation across multiple cores with multidplyr. It seems like it's a surprisingly effective idea and makes me happy whenever I think about it.

**Interviewer:** We have another one from the audience. Recently we have been moving from traditional data formats to things like graphs to describe interactions in social networks, issues and problems of natural language processing. In your opinion, what are the challenges in terms of new programming tools and statistical theory to handle this new kind of data?

**Hadley:** I'm not super well poised to answer that question because I've decided rectangular data is my area of specialty. I think it's interesting how much even of the statistical methodology behind these things—everything is still always powered by matrices, and at some point you've got to get that data into some kind of rectangle.

It's interesting to me that matrices seem to power everything on the theory side. Then there's the question of how do you efficiently construct those matrices, or when you have matrices that are very sparse, that are mostly filled with zeros, are there better ways of representing that than as an actual rectangle of so many rows and so many columns in memory?

I don't know. That's interesting to me too, the surprising effectiveness of the data frame or the matrix and how many different types of data you can force into that shape and it still seems to be reasonably effective.

**Interviewer:** Let me see, we have another one here. There's a huge segment of the market that uses Excel as their main tool for straightforward data analysis. How well do you think this tool serves its need?

**Hadley:** Excel is interesting. Excel is going to be around, I don't know, while humanity survives, something like Excel is going to exist. Partly because it's such a great model, it's so obvious: everything is there in front of you, you can see it and interact with it. Then people use it for all sorts of things other than data analysis.

**Interviewer:** You can't be more rectangular than that, right?

**Hadley:** Yeah, exactly. But the problem with Excel is it's fundamentally unreproducible. There's no way of telling: how did you end up with these numbers? It's very easy to accidentally sort one column of a table instead of sorting all the other columns with it, and then if you don't notice that right away, it's gone.

One group of people who I've talked to from very different industries who have been so excited to learn R is people whose big part of their job is, every month they get sent 20 different spreadsheets from different parts of the organization, and their job is to copy and paste the right parts of the spreadsheet into one big giant spreadsheet. It's a frustrating job, it's high stakes, you don't want to make a mistake. Those people, when they learn a little bit of programming to automate that, it gets rid of this job that they hated doing and it runs it so much faster. That's been a frequent source of big wins, turning people from Excel users into people who really love R.

**Interviewer:** We have a technical question here. Vinicius, go for it.

**Vinicius:** Just a follow-up. I think there's something cultural in this matter as well, because sometimes your boss doesn't understand R, and it's hard to explain: yes, you give me an input in Excel and I will give this output. If you want to understand what happened in the midway, this is the script. I think with time and culture that can change.

**Hadley:** Absolutely.

**Interviewer:** Another super technical question here: if memory leaks when you use C to write your libraries is an issue, is it a frequent issue? How do you handle the risk of memory leaks, and have you considered using the language Rust?

**Hadley:** I think fortunately most of the code we write in C doesn't require that much complicated memory allocation. Often we ask R to make us a vector and then we fill that vector in. There are certainly cases where it has caused problems, and we've had small memory leaks that have taken days or weeks to track down.

I think Rust is definitely a solution, or a possible solution to that. I think it's still a little tricky to get a Rust package onto CRAN. I know people have done it. I think it's mostly tricky out of unfamiliarity.

Rust seems like an interesting, cool language, and I know some people on my team are playing around with it, but I don't know, that'll be a big switch for us to go from C++ to Rust. Not saying it wouldn't necessarily be worthwhile, but we have to put a lot of time into it.

## Data privacy and collecting personal information

**Interviewer:** Hadley, can you share your views on data privacy? We live in an era when big tech knows a lot about us, our consuming habits and things. What's your view on this?

**Hadley:** I don't have any professional views on this, I guess, but personally it seems pretty, I don't know, unappealing. I come from New Zealand, which has very strong privacy laws, versus the US, which does not. There are weird things like this idea of identity theft, which is so easy in the US because the data privacy laws are so slack, and it's very easy to get this information that allows you to impersonate another being.

I find it's worrying. It doesn't seem to be anything that I can do about it personally. I think at the end of the day, a lot of this data isn't that valuable. It's easier to use it for nefarious purposes than to deliver real value for your business, and I think a lot of businesses should stop collecting it and they would be better off.

But there are just so many stories about the magic of AI that if you collect enough data and pour it into some magical artificial intelligence, you'll increase your profits, and I don't know.

![Hadley is seated on camera, turned slightly to one side.](images/03470.jpg)

**Interviewer:** Yeah, that's kind of okay. Most of it is just noise.

**Hadley:** Yeah, exactly.

**Interviewer:** Mr. Wickham, we're reaching the one-hour mark and we'd like to ask you if you have a little bit more time for the last questions or if you want to close.

**Hadley:** Unfortunately, I have to run to another meeting, sorry.

**Interviewer:** The mini ggplot2 question will have to be on another occasion, right? Thank you very much, Hadley. We are very honored to have you here, and thank you for arranging some time to talk to us.

**Hadley:** Thanks very much for having me. Bye, everyone.

**Interviewer:** Bye, guys. Thank you very much.

**Hadley:** Bye.
