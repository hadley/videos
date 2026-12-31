# Spreadsheets, bikes, and the accidental empire of R packages

**Hadley:** Yep.

**Michael Chow:** You work on the tidyverse, which is a collection of tools in R.

**Hadley:** Yep. I noticed you're wearing the tidyverse socks.

**Michael Chow:** I'm repping the tidyverse a little bit.

**Hadley:** Nice.

**Michael Chow:** I think you also produced this sock. Is that—

**Hadley:** Yep.

**Michael Chow:** But the tidyverse is a collection of R tools to make data science easy and delightful in R.

**Hadley:** Yep.

**Michael Chow:** I was hoping we could talk through the history.

**Hadley:** Yeah.

## Early data analysis and the origins of tidy data

**Michael Chow:** Maybe to start out, we could go back to the very beginning, which is your very first data analysis.

![The interviewer sits on the right, gesturing toward the guest across a coffee table.](images/00074.jpg)

The interview turns to the guest’s first data analysis.

**Hadley:** That would have been at the University of Auckland, where I did my undergraduate in statistics. I don't remember my first data analysis, but I remember my first R code because I still have some of the files where it's like R code written inside a Word document that I clearly copied and pasted to run it somewhere else. But we didn't really do data analysis in the statistics undergrad, which is a little odd in retrospect.

I think probably it would have been during my PhD when I started to learn more about exploratory data analysis, and I also had an assistantship that was helping PhD students in other departments analyze their data. That's when I was forced to be like, okay, now I've got to take this random PhD student in a random discipline with some data and some questions and think about, how do I use what I know about statistics to answer those?

**Michael Chow:** It was like a consulting thing. Is that right? You were rotating through.

**Hadley:** Yeah. But it was interesting because you learned a little bit about consulting too because you saw a bunch of different people, but also sometimes if the person didn't like the answer they got from you, they would try other consultants in the same team to see if they could get a different answer that they preferred.

**Michael Chow:** Oh, interesting. This is like competitive helpful data analysis.

**Hadley:** Kind of, because they're like, “I want a significant p-value so I can publish this.” If you don't give them a significant p-value, then they'll go to someone else and try and try again, which is fascinating. Reproducible data analysis and the reproducibility crisis and all this kind of stuff, you get to see that firsthand.

**Michael Chow:** Yeah, that's pretty brutal, I feel like.

**Hadley:** Yeah, but at the same time, nothing malicious, but just people trying. They've spent their last three years collecting this data and they want to be able to publish something for their PhD, and it's pretty tough to say, “No, sorry.”

**Michael Chow:** Sure. Yeah, that's fair when they put all the time into, I guess, data collection and got to this stage now finally where they're ready to publish.

**Hadley:** Yeah. And it's not like they're just getting data out of a database. They're going out in the field collecting data. I remember there was one case there were missing values because there was a bear in the field on that day, so they couldn't even go to collect their data, or growing plants, stuff that takes years.

That was also my introduction to how people naturally record data in Excel spreadsheets, and that is what led me to a lot of work around tidy data because I can look at this and be like, this is not the way I would organize it, but why would I organize it a different way, and then how do I get it from how it was to where it should be?

## Building databases with Microsoft Access

**Michael Chow:** Yeah, for sure. I seem to recall someone saying that you were wrangling spreadsheets as a kid, or had some pretty early—you cut your teeth on spreadsheets pretty young. Is that—

**Hadley:** Or databases first.

**Michael Chow:** Yeah.

**Hadley:** I guess when I was about 15, I got really into Microsoft Access. Obviously a very nerdy child, but I was really into it. A lot of my dad's career had been around databases, so he supported me in that. I had part-time jobs developing databases for his work, or had another part-time job doing database documentation, so I was familiar with that.

I also remember one of Dad's friends at AgResearch in New Zealand was really into Excel, and he had implemented a rotating 3D scatter plot in Excel, and I was blown away by how cool that was.

![Seated on a sofa, the guest gestures with both hands as he talks about a rotating 3D scatter plot.](images/00319.jpg)

The guest recalls an early Excel visualization.

And then, while I was in university, I developed a database for the Northern Regional Health Genetic Health Service, which is one of the health departments that helps people do prenatal screenings and detect genetic anomalies and stuff. And then I completely forgot about that, but then one of my friends graduated from med school, ended up working at the Northern Regional Health Genetic Service like 10 years later, and they were like, “I open it up and it had your name on it,” and they were like, “We're still using your database.”

**Michael Chow:** Yeah, that's fun.

**Hadley:** Except because it'd been like 10 years with no maintenance, they were like, “Your database is like, everyone hates it. It's so unreliable.” And I was like, “Oh, that's a little bittersweet.”

They're like, “10 years on, we still use it, it's still there, and we hate you for it.” But then they had to spend like a quarter of a million dollars replacing it with something professional, and I was like, “Oh,” I was vindicated again because they probably paid me like $10,000 to develop it or something.

## Early R packages, reshape and ggplot2

**Michael Chow:** Is it in your time when you were doing a lot of the consulting and then in grad school that you ended up building reshape and ggplot2 out of those? Oh, cool. And were people building R packages at the time? Like, what was that?

**Hadley:** Not really. I guess I created my first R package when I did my master's at the University of Auckland. That was for visualizing microarrays, like the bioinformatics data. That package does not exist today, but I think that because I was at the University of Auckland, the birthplace of R, creating an R package felt natural.

That led to this whole other thread of my work, which is I started creating so many R packages that I needed to create other packages to make making packages easier. And that spiraled into a lot of other tooling that made my life and other people's lives easier.

**Michael Chow:** Yeah, a lot of your early work too, working on reshape and ggplot, they're pretty unusual for statistics departments. Is that—

**Hadley:** Yeah, I think that's probably still true today. My PhD thesis was reshape, ggplot2, and then another paper on model visualization. I didn't have a bunch of equations, I wasn't proving theorems. It was pretty lucky, I think. I had really supportive advisors, Di Cook and Heike Hofmann, that made that possible.

Afterwards I realized, particularly at Rice when I was a faculty member, there's some component of mutually assured destruction in PhD theses because every person is both the main advisor on someone's thesis and a co-advisor on other students. If someone rejects your student, then you're going to be like, “Okay, well maybe your student doesn't pass,” and then everyone, the spiral, and no PhD student will graduate.

What that effectively means is there's a lot of freedom. As long as your major advisor is happy with what you do, then you can get through. I was pretty lucky that I did that. At the time, that work wasn't really understood particularly or appreciated and was definitely weird for statistics.

**Michael Chow:** Yeah, thanks so much for the background. I feel like it's really incredible to hear how these early packages got started.

![In a wide shot, the guest listens from the sofa while the interviewer gestures from a chair opposite him.](images/00556.jpg)

The interviewer reflects on the origins of the early packages.

## Joining RStudio and learning C++

**Michael Chow:** I think one thing I'm really curious about is as you transitioned from more academic work and as you rolled out some of these packages and they got adoption, I know in 2012 you joined RStudio, and I'm really curious what that looked like as you had this little system of packages going and made that jump. What was that like?

**Hadley:** That was a really pretty amazing time for me because I'd moved from academia, where the packages were kind of valued, but mostly to prove in academia the packages had value, I had to turn them into papers somehow. That pushes you in this relentless part of making new things. You can't write a paper about a version update to a package.

That didn't feel super compelling to me. I could see all of these problems I really wanted to work on. When I started at RStudio, it was like this amazing, oh, there's nothing on my calendar. I can spend all day programming. That's what I did.

Around that time, I guess that was when I started learning C++, and there was something about the process of learning that that felt like I got addicted to writing C++ code in the way 10 years previous I was addicted to playing Age of Empires or whatever. There was something about this kind of perfect on-ramp of challenge and results, and I got really excited. I remember I was waking up at 5:00 a.m. and rolling out of bed and starting to write C++ code.

**Michael Chow:** I saw you mentioned JJ helped you with C++. Are you saying you're throwing emails at each other, or like?

![The camera focuses on the guest listening as the interviewer, partly visible in the foreground, asks about JJ’s help.](images/00676.jpg)

The conversation turns to help with C++.

**Hadley:** Yeah, we were chatting. I was reading books and stuff, but he was there whenever I got stuck with something I couldn't understand, whenever I needed to talk something through with someone. He was there, and that was incredible. That was so valuable.

I still think one of the best compliments I got in my life was when JJ described me as an intermediate C++ programmer. I was like, wow, that's like—

**Michael Chow:** There's something about a dig, a kind of barbed compliment, I feel like.

**Hadley:** But someone like JJ calling someone an intermediate C++ programmer, I was like, wow, I—

**Michael Chow:** I guess for broader context, I forgot, JJ Allaire is the CEO or president, one of the founders of Posit.

**Hadley:** He was the CEO of RStudio at the time.

## Building the tidyverse team and focusing on packages

**Michael Chow:** I do feel like something I noticed talking to some of the tidyverse team, it does feel like over the next couple years there was this revenge of the C++ users, as I understand it. I heard something about two people on your team, Jim Hester and Lionel Henry, who came in around 2015, 2016. Jim Hester uses Vim, Lionel uses Emacs. Maybe you recruited a C++ nerd army. Can you say a bit about their stack and—

**Hadley:** That was the time where I was like, okay, clearly C++ opens a lot of doors, both in terms of performance for R packages, but also connecting to existing tools written in C and C++. That was when I got the opportunity through RStudio to grow my team, to hire some people. That was very high on my list because I was a fine R programmer, I was an okay C++ programmer, but that's where I felt like there was leverage to connect R to more systems, to make R packages that are faster and do more things.

Both Jim and Lionel I had interacted with a bunch on GitHub already, so they felt like they were safe hires because I knew I could work with them.

**Michael Chow:** Lionel mentioned that you essentially, after a little bit of collaborating, sent him an email that was like, hey, I need C++ programmers, are you interested? According to Lionel, he said yes, but he didn't consider himself a C++ programmer, so for the next month I think he frantically studied C++. I don't know if that—

**Hadley:** I did not know that, but that doesn't surprise me.

**Michael Chow:** I was surprised too because I think at this time, as you're spinning people up, talking to the tidyverse team, and this is one thing I'm curious about, is your approach to tools, like what you choose to focus on.

![A wide shot shows two men seated across from each other in a lounge. The long-haired interviewer gestures as the other man listens.](images/00865.jpg)

Discussing how to choose which tools to focus on.

**Hadley:** It was around that time where I had so many R packages that I couldn't work on all of them simultaneously. There's too much context and background knowledge to load up into my brain, and so I started being pretty disciplined about saying I'm only going to focus on this repo for now and I'm going to ignore everything else.

That's obviously going to be bad because you end up in these situations where someone does a cool, useful contribution and it sits there for a year. But I decided I had to do that in order to remain sane and a functioning human and to keep making traction on stuff. Keeping my focus narrow, but regularly switching it between different projects, I think that has been super useful.

But it is really tough to get past that, like, oh, people are doing stuff and I'm ignoring them.

## Why forcats exists

**Michael Chow:** Sure. Thinking about workflow, this idea you're switching between packages and focused on one. Another one I'm curious about is forcats, which is around the time you started the tidyverse and the tidyverse team.

It's a quirky package, but the reason I'm curious is Jenny Bryan on your team told me that you were anti-factor at the time. For background, forcats is a package to wrangle factors and make them nice or fun to use. I was surprised she mentioned, you two chatting, she said you were anti-factor and she incepted it in your brain.

**Hadley:** I think that was interesting because once she persuaded me, the switch flipped and I was like, oh, okay, I should create this. I felt like there was this outpouring of functions that I had always needed, but I'd never noticed, and once I had the place to put them, it was super useful.

I think the other thing that I took away from that is the importance of having this team of people I trust. When Jenny says something, even if I don't fully believe it or agree, I'm like, yeah, it's worth my time to process this and think about it, compared to some random person filing a GitHub issue. That's not necessarily going to be convincing because of the people who randomly file GitHub issues, most of them are not going to persuade me to create an entirely new package or tackle something a totally different way.

![The man in a white shirt gestures with both hands while talking; the interviewer is blurred in the foreground.](images/01029.jpg)

The value of a trusted team.

I felt the benefit of having a team of people you trust and you work closely with and who can call you out when you're making a mistake in a way that I wouldn't listen to if it was coming from a stranger. That was very important.

## Developing vctrs and handing over package ownership

**Michael Chow:** I guess the last situation I was curious about is vctrs. I know Davis on your team started doing other stuff, like a lot of tidymodels, and got pulled into, absorbed into vctrs. Could you say a bit about that path he took? Because I'm so curious about how these people are either incepting you or getting drawn to packages.

**Hadley:** I don't even remember how that—I think Davis started in tidymodels, but I think he was always pretty interested in the low-level programming as well, and that drew him towards problems at the intersection between tidyverse and tidymodels.

vctrs was this attempt to try and pull out some underlying principles of vectors, and if you want to create a new vector class, what are the things you need to do and think about? And then how do we plumb those into the rest of the tidyverse so other people can extend the tidyverse without having to do pull requests into every single package?

I don't know, we spent a lot of effort on that package.

I'm still not 100% convinced it was worth it, or maybe we could have found a way to solve the same problem with less effort, but it certainly did force us to think about some of the low-lying invariants about data frames and things where base R is a little bit murky or sloppy. Base R has these recycling rules, which are, when you have vectors of two different lengths, what happens.

![In a wide shot, the man in white gestures as he speaks, while the interviewer listens from across the room.](images/01164.jpg)

Discussing data frames and recycling rules in R.

We talk about recycling rules like there's one set of recycling rules, but if you look carefully, you can figure out in different functions I've implemented things slightly differently. There are three or four different variations of recycling rules. That was interesting, thinking about that, and that ended up with our own tidyverse recycling rules, where we only ever recycle vectors of length one.

But that process of thinking about—and to me, the only way you can think precisely about any of these programming things is program them and try them out, because that forces the vague ideas in your head to very concrete reality that you can—

**Michael Chow:** You're saying vctrs is you all working through it?

**Hadley:** Yeah, collectively, with code to keep us 100% honest about: does this work or not?

**Michael Chow:** I'm curious about how someone like Davis goes from contributing to something like vctrs to being the boss of vctrs. Could you say a bit about what that path looks like?

**Hadley:** I think it's a pretty gradual process. To some extent, this happens to people who work for the tidyverse team and ordinary outside people who contribute a bunch. Over time, as you get more and more comfortable and you have contributed to more and more piece parts, it becomes pretty natural for the existing contributors to start to cede authority and say, “You probably know more about this than us by now.” And then soon you're the boss, you get to make the decisions.

**Michael Chow:** Are you just chucking them the keys or are you knighting them?

**Hadley:** Yeah, we have a process. It's fairly informal, but we have a governance doc that we have some steps written down. But a lot of the governance process was written initially to help me feel safer giving the keys away, because that felt pretty nerve-wracking at first.

Now that I've done it five or six times and no one's done anything bad, everyone's been really grateful to have the opportunity and made the most of it, it feels pretty easy for me to say, “Hey, okay, you can now contribute to this directly without my required oversight.”

## Using LLMs from R with ellmer

**Michael Chow:** Oh, cool. That's awesome. And then to get us out of the weeds, because I know there's a lot of package contributor chat, I'd be curious what you're interested in today then.

**Hadley:** Like everyone, I guess it's AI and LLMs. I've been spending a lot of time working on ellmer, which is a package to use LLMs from R, which is the infrastructure to make it happen, making sure you can call ChatGPT or Anthropic APIs and get the results back in ways that are convenient to you as an R user.

What I'm still hoping to do more of is get into how can you use LLMs as an R programmer or as a data scientist to make your life easier, better, more fun in some way. I'm hoping to get out of the weeds of ellmer soon and get into actually using this to do cool stuff.

**Michael Chow:** Do you have a sense of how you'll unpack that problem, how to use LLMs effectively? I know you just mentioned using it.

![A close-up shows the long-haired interviewer extending a hand toward the other man, who is blurred in the foreground.](images/01398.jpg)

Asking about using LLMs effectively.

**Hadley:** Not really, I guess. I think it feels to me it's in this stage where I don't have any kind of big cohesive theory in my head of how all the pieces fit together. That means trying stuff out, playing around, figuring out lots of little things that might be useful in the hope that over time that accumulates, and then I'm eventually able to say, “Okay, there's four main ways you're going to find using LLMs useful, and those four ways can be divided up further into these seven subways.”

But no, I have no real sense of what that is yet, which is a totally new thing, which is both exciting and a little scary. What does that mean to be a data scientist today? It's very clearly very different than when I started my career.

**Michael Chow:** Do you feel like as part of your due diligence in finding out how to best wrangle LLMs that you will need to do a little bit of vibe coding? Do you feel like that's part of the—

**Hadley:** I think so. I've done a little bit of it, and I think it is fascinating and empowering to be able to tackle areas which I know nothing about and I can now get traction on pretty easily. It's also scary because I'm writing code that I don't really understand. Where does it go from here?

But I think certainly it feels like LLMs give you the ability to be an intermediate programmer in any language or any tool with very little effort. That's exciting. That gives you the capability to do a lot of things you couldn't before, but once you get past that initial cool prototype, where does it go from there? I think that's an open question.

## Trading a Shiny book for a bike

**Michael Chow:** Yeah, the next step. I guess the last thing I'm curious about, which is a total tangent, but is it true that you wrote a textbook on Shiny in exchange for a bicycle, a custom bicycle?

**Hadley:** That is correct. Although it was more like I gave Joe Cheng, the author of Shiny, the gift of writing a book for him about Shiny. Then after the book was written, he was like, “Oh, can I build you a bike to say thanks?”

**Michael Chow:** Yeah, I love that.

**Hadley:** I like writing books and he likes building bikes, so it worked out really well. We both got to do something we enjoyed and got something that we wouldn't have done ourselves out of it.

**Michael Chow:** I feel like it helps a lot too that I don't know how many people in the world love writing books. To drop in and write a book for someone about their thing is a pretty big stunt. You kickflipped over the Shiny docs, I feel like.

Because you do have so many books, what do you like about it? Like, what?

![Two men sit facing each other, with a stack of books on the table between them.](images/01578.jpg)

Two people discuss writing books.

**Hadley:** I don't know, now I'm in the habit of it, and so it's easy to keep going with the habit. I think I do generally like this sort of tidying idea: how do you organize information in a way that makes sense and is elegant and helps people learn it better? I think there's something I find intellectually satisfying about that.

There's something nice about writing a book about someone else's things because you can be like, “Oh, and this bit's not that good,” or “It's a little bit faffy to use.” Whereas when I write stuff about the tidyverse, I'm like, “Oh, I should fix that.” It's nice, then I can write the book about this thing as it is without having to worry about making it better as I go.

**Michael Chow:** It's pretty wild. As I was preparing for this discussion, I did at some point try to figure out how many books you're writing right now or have written, and I do feel like it was pretty unclear. Do you have a sense for how many books you're writing right now? How many sticks are on the fire?

**Hadley:** There's the third edition of the ggplot2 book, which is kind of on hold currently. I guess there's the tidyverse design principles, which is also on hold currently. And the R in Production book, which is what I'm trying to focus on, but I've mostly been pulled away into LLM stuff, so three.

**Michael Chow:** Is there an LLM book cooking?

**Hadley:** No. I think no. I do not want to write a book about LLMs. Maybe once I finish three other books, but.

But at the same time, I've written a lot of vignettes about LLMs for the ellmer package, so it's not a book, but there's still quite a lot of writing going on there.

**Michael Chow:** Yeah, jeez.

**Credits:** The Test Set is a production of Posit PBC, an open source and enterprise tooling data science software company. This episode was produced in collaboration with branding and design agency Ají.

For more episodes, visit thetestset.co or find us on your favorite podcast platform.
