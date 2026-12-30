# Spreadsheets, bikes, and the accidental empire of R packages

Welcome to The Test Set. Here we talk with some of the brightest thinkers and tinkerers in statistical analysis, scientific computing, and machine learning, digging into what makes them tick plus the insights, experiments, and OMG moments that shape the field. On this episode, we sit down with Hadley Wickham, Hall of Fame statistician, open source programmer, writer, and Chief Scientist at Posit. I'm Michael Chow. Thanks for joining us.

You're the Chief Scientist at Posit, formerly RStudio, and you created this really great ecosystem of R packages for making data analysis delightful in R.

Yep.

And you work on the tidyverse, which is a collection of tools in R.

Yep. And I'm also wearing the tidyverse socks.

Yeah, I'm repping the tidyverse a little bit.

Nice.

You also, I think you produced this sock. Is that—

Yep.

Yeah. But the tidyverse is a collection of R tools to make data science easy and delightful in R.

Yep. Yeah.

So I was hoping we could talk a little bit through the history.

Yeah.

And maybe to start out, we could just go back to the very beginning, which is your very first data analysis.

So that would have been at the University of Auckland, where I did my undergraduate in statistics. I don't remember my first data analysis, but I remember my first R code because I still have some of the files where it's like R code written inside a Word document that I clearly copied and pasted to run it somewhere else. But we didn't really do data analysis in the statistics undergrad, which is a little odd in retrospect.

So I think probably it would have been during my PhD when I really started to learn more about exploratory data analysis, and I also had an assistantship that was helping PhD students in other departments analyze their data. So that's when I was really forced to be like, okay, now I've got to take this random PhD student in a random discipline with some data and some questions and think about, how do I actually use what I know about statistics to answer those?

And you were kind of, it was sort of like a consulting thing. Is that right? So you were rotating through.

Yeah. But it was sort of interesting because you learned a little bit about consulting too because you saw a bunch of different people, but also sometimes if the person didn't like the answer they got from you, they would try other consultants in the same team to see if they could get a different answer that they preferred.

Oh, interesting. So this is like competitive helpful data analysis.

Well, kind of because, you know, they're like, “I want a significant p-value so I can publish this.” And so if you don't give them a significant p-value, then they'll go to someone else and try and try again, which is fascinating. Reproducible data analysis and the reproducibility crisis and all this kind of stuff, you get to see that kind of firsthand.

Yeah, that's pretty brutal, I feel like.

Yeah, but at the same time, nothing malicious, but just people trying, you know, they've spent their last three years collecting this data and they want to be able to publish something for their PhD, and it's pretty tough to say, “No, sorry.”

Sure. Yeah, that's fair when they put all the time into, I guess, data collection and just got to this stage now finally where they're ready to publish.

Yeah. And it's not like they're just getting data out of a database. Like they're going out in the field collecting data. I remember there was one case there was missing values because there was a bear in the field on that day, so they couldn't even go to collect their data, or growing plants, stuff that takes years.

That was also my introduction to just how people kind of naturally record data in Excel spreadsheets, and that is really what led me to a lot of work around tidy data because I can look at this and be like, this is not the way I would organize it, but why would I organize it a different way, and then how do I get it from how it was to where it should be?

Yeah, for sure. And I seem to recall someone saying that you actually were wrangling spreadsheets as a kid, or had some pretty early—you cut your teeth on spreadsheets pretty young. Is that—

Yeah, or I mean databases really first.

Yeah.

So I guess when I was about 15, I got really into Microsoft Access, like obviously a very nerdy child, but I was really into it. My dad had, a lot of his career had been around databases, so he kind of supported me in that. I had part-time jobs developing databases for his work, or had another part-time job doing database documentation, so I was kind of familiar with that.

And then I also remember one of Dad's friends at AgResearch in New Zealand was really, really into Excel, and he had implemented a rotating 3D scatter plot in Excel, and I was just blown away by how cool that was.

And then I also developed, while I was in university, I developed a database for the Northern Regional Health Genetic Health Service, which is one of the health departments that helps people do prenatal screenings and detect genetic anomalies and stuff. And then I completely forgot about that, but then one of my friends graduated from med school, ended up working at the Northern Regional Health Genetic Service like 10 years later, and they were like, “I open it up and it had your name on it,” and they were like, “We're still using your database.”

Yeah, that's fun.

Except because it'd been like 10 years with no maintenance, they were like, “Your database is like, everyone hates it. It's so unreliable.” And I was like, “Oh, that's a little bittersweet.”

They're like, “10 years on, we still use it, it's still there, and we hate you for it.” But then they had to spend like a quarter of a million dollars replacing it with something professional, and I was like, “Oh,” I was vindicated again because they probably paid me like $10,000 to develop it or something, so.

And is it in your time when you were doing a lot of the consulting and then in grad school that you ended up building sort of reshape and ggplot2 out of those? Oh, cool. And were people just building R packages at the time? Like, what was that?

Not really. I guess I created my first R package when I did my master's at the University of Auckland. That was for visualizing microarrays, like the bioinformatics data. That package does not exist today, but I think that just because I was at the University of Auckland, the birthplace of R, creating an R package felt natural.

That sort of led to this whole other thread of my work, which is I started creating so many R packages that I needed to create other packages to make making packages easier. And that kind of spiraled into a lot of other tooling that just made my life and other people's lives easier.

Yeah, a lot of your early work too, working on reshape and ggplot, they're pretty unusual for statistics departments. Is that—

Yeah, I think that's probably still true today. And, you know, my PhD thesis was basically reshape, ggplot2, and then another paper on model visualization, which is really, you know, I didn't have a bunch of equations, I wasn't proving theorems. So it was pretty lucky, I think. I had really supportive advisors, Di Cook and Heike Hofmann, that made that possible.

Afterwards I sort of realized, particularly at Rice when I was actually a faculty member, there's a little bit of PhD theses, there's some component of mutually assured destruction because every person is both the main advisor on someone's thesis and a co-advisor on other students. So if someone rejects your student, then you're going to be like, “Okay, well maybe your student doesn't pass,” and then everyone, the spiral, and no PhD student will graduate.

So what that effectively means is there's a lot of freedom. As long as your major advisor is happy with what you do, then you can get through. And I was pretty lucky that I did that. And at the time, that work wasn't really understood particularly or appreciated and definitely, you know, weird for statistics.

Yeah, thanks so much for the background. I feel like it's really incredible to hear how these sort of early packages got started.

I think, yeah, one thing I'm really curious about is as you transitioned from more academic work and as you rolled out some of these packages and they got adoption, I know in 2012 you joined RStudio, and I'm really curious what that looked like as you sort of had this little system of packages going and made that jump. What was that like?

Yeah, that was a really pretty amazing time for me because I'd moved from academia, where the packages were kind of valued, but mostly to prove in academia the packages had value, I had to turn them into papers somehow. And that sort of pushes you in this relentless part of making new things. You can't write a paper about a version update to a package.

And that just didn't feel super compelling to me. I could see all of these problems I really wanted to work on. So when I started at RStudio, it was just like this amazing, like, oh, there's nothing on my calendar. I can just spend all day programming. And that's basically what I did.

And around that time, I guess that was sort of when I started learning C++, and there was something about the process of learning that that felt like I kind of got addicted to writing C++ code in the way 10 years previous I was addicted to playing Age of Empires or whatever. There was something about this kind of perfect on-ramp of challenge and results, and I got really excited. I remember I was waking up at 5:00 a.m. and rolling out of bed and starting to write C++ code.

And I saw you mentioned JJ helped you with C++. Are you saying you're throwing emails at each other, or like?

Yeah, we were chatting. I was reading books and stuff, but he was there whenever I got stuck with something I couldn't understand, whenever I just needed to talk something through with someone. He was there, and that was incredible. That was so, so valuable.

And I still think one of the best compliments I got in my life was when JJ described me as an intermediate C++ programmer. I was like, wow, that's like—

There's something about a dig, a kind of barbed compliment, I feel like.

But someone like JJ calling someone an intermediate C++ programmer, I was like, wow, I—

And I guess for broader context, I forgot, JJ Allaire is the CEO or president, was one of the founders of Posit. And so—

He was the CEO of RStudio at the time.

Yeah. And I do feel like something I noticed talking to some of the tidyverse team, it does feel like over the next couple years there was this kind of revenge of the C++ users, as I understand it. I heard something about two people on your team, Jim Hester and Lionel Henry, who came in sort of around 2015, 2016. Jim Hester uses Vim, Lionel uses Emacs. And so something about maybe you recruited kind of a C++ nerd army. And can you say a bit about their stack and—

Yeah, I mean, that was the time where I was like, okay, clearly C++ opens a lot of doors, both in terms of performance for R packages, but also connecting to existing tools written in C and C++. And that was when I got the opportunity through RStudio to hire, to grow my team, to hire some people. That was very, very high on my list because I was a fine R programmer, I was an okay C++ programmer, but that's where I really felt like there was leverage to connect R to more systems, to make R packages that are faster and do more things.

And then both Jim and Lionel I had interacted with a bunch on GitHub already, so they felt like they were kind of safe hires because I knew I could work with them.

Lionel mentioned that you essentially, after a little bit of collaborating, sent him an email that was like, hey, I need C++ programmers, are you interested? And according to Lionel, he said yes, but he didn't consider himself a C++ programmer, so for the next month I think he just frantically studied C++. I don't know if that—

I did not know that, but that doesn't surprise me.

And I was surprised too because I think at this time, as you're spinning people up, talking to the tidyverse team a little bit, and this is one thing I'm really curious about, is your approach to tools, like what you choose to focus on.

Yeah, it was really around that time where I just had so many R packages that I couldn't work on all of them simultaneously. There's just too much context and background knowledge to kind of load up into my brain, and so I started being pretty disciplined about saying I'm only going to focus on this repo for now and I'm going to ignore everything else.

And that's obviously going to be bad because you end up in these situations where someone does a cool, useful contribution and it just sits there for a year. But I decided I just had to do that in order to remain sane and a functioning human and to keep making traction on stuff. So keeping my focus narrow, but regularly switching it between different projects, I think that has been super, super useful.

But it is really tough to get past that, like, oh, people are doing stuff and I'm ignoring them.

Sure. Yeah, thinking about workflow, this idea you're switching between packages and really focused on one. Another one I'm really curious about is forcats, which is around the time you kind of started the tidyverse and the tidyverse team.

It's kind of a quirky package, but the reason I'm curious is Jenny Bryan on your team told me that you were sort of anti-factor at the time. So for background, forcats is a package to kind of wrangle factors and make them nice or fun to use. And I was surprised she mentioned, yeah, you two just chatting basically, she said you were anti-factor and she basically incepted it in your brain.

Yeah, I think that was interesting because once she persuaded me, the switch flipped and I was like, oh, okay, I should create this. And I just felt like there was this outpouring of functions that I had always really needed, but I'd never really noticed, and once I had the place to put them, it was super useful.

And I think the other thing that I took away from that is just the importance of having this team of people I trust. When Jenny says something, even if I don't fully believe it or agree, I'm like, yeah, it's worth my time to really process this and think about it, compared to some random person filing a GitHub issue. That's not necessarily going to be convincing because of the people who randomly file GitHub issues, most of them are not going to persuade me to create an entirely new package or tackle something a totally different way.

So I felt the benefit of having a team of people you trust and you work closely with and who can call you out when you're making a mistake in a way that I wouldn't listen to if it was just coming from a stranger. That was very important.

I guess the last sort of situation I was really curious about is vctrs. So I know Davis on your team started kind of doing other stuff, like a lot of tidymodels, and sort of got pulled into, really absorbed into vctrs. Could you say a bit about kind of that path he took? Because I'm so curious about how these people are either incepting you or kind of getting drawn to packages.

I don't even really remember how that—except, yeah, I think Davis started in tidymodels, but I think he was always pretty interested in the low-level programming as well, and that kind of drew him towards problems at the intersection between tidyverse and tidymodels.

And vctrs was this attempt to try and pull out some underlying principles of vectors, and if you want to create a new vector class, what are the things you need to do and think about? And then how do we plumb those into the rest of the tidyverse so basically other people can extend the tidyverse without having to do pull requests into every single package?

I'm still not—I don't know, we spent a lot of effort on that package.

I'm still not 100% convinced it was worth it, or maybe we could have found a way to solve the same problem with less effort, but it certainly did force us to really think about some of the low-lying invariants about data frames and things where base R is a little bit murky or sloppy. Base R has these recycling rules, which are basically, when you have vectors of two different lengths, what happens.

And we kind of talk about recycling rules like there's one set of recycling rules, but if you look really carefully, you can figure out in different functions I've implemented things slightly differently. So there's actually three or four different variations of recycling rules. And so that was sort of interesting, really thinking about that, and that ended up with our own tidyverse recycling rules, where we only ever recycle vectors of length one.

But that process of really thinking about—and to me, the only way you can think precisely about any of these programming things is actually program them and try them out, because that forces the vague ideas in your head to very concrete reality that you can actually—

You're saying vctrs is you all working through it, kind of?

Yeah, collectively, with code to keep us 100% honest about, does this work or not?

I'm really curious about how someone like Davis goes from contributing to something like vctrs to kind of being the boss of vctrs. Could you say a bit about what that path looks like?

Yeah, I think it's a pretty gradual process. And to some extent, this happens to people who actually work for the tidyverse team and just ordinary outside people who contribute a bunch. Over time, as you get more and more comfortable and you kind of have contributed to more and more piece parts, it just becomes pretty natural for the existing contributors to start to just cede authority and say, “You probably know more about this than us by now.” And then soon you're the boss, you get to make the decisions.

And are you just chucking them the keys or are you knighting them?

Yeah, we have a little bit of a process. It's fairly informal, but we have a governance doc that we kind of have some steps written down. But really, a lot of the governance process was kind of written initially to help me feel safer giving the keys away, because that felt pretty nerve-wracking at first.

Now that I've done it five or six times and no one's done anything bad, everyone's been really grateful to have the opportunity and made the most of it, it feels pretty easy for me to say, “Hey, okay, you can now contribute to this directly without my required oversight.”

Oh, cool. Yeah, that's awesome. And then just to get us out of the weeds, because I know there's a lot of package contributor chat, I'd be curious what you're interested in today then.

Yeah, I mean, like everyone, I guess it's AI and LLMs. So I've been spending a lot of time working on ellmer, which is a package to use LLMs from R, which is really the kind of infrastructure to make it happen, just making sure you can call ChatGPT or Anthropic APIs and get the results back in ways that are convenient to you as an R user.

What I'm still hoping to do more of is really get into how can you actually use LLMs as an R programmer or as a data scientist to make your life easier, better, more fun in some way. So I'm hoping to kind of get out of the weeds of ellmer soon and get into actually using this to do cool stuff.

Yeah, do you have a sense of how you'll kind of unpack that problem, how to use LLMs effectively? I know you just mentioned using it.

Not really, I guess. I mean, I think it feels to me it's in this stage where there's no—I don't have any kind of big cohesive theory in my head of how all the pieces fit together. And so that just means trying stuff out, playing around, figuring out lots of little things that might be useful in the hope that over time that kind of accumulates, and then I'm eventually able to say, “Okay, there's four main ways you're going to find using LLMs useful, and those four ways can be divided up further into these seven subways.”

But no, I have no real sense of what that is yet, which is just a totally new thing, which is both kind of exciting and a little scary. And what does that mean to be a data scientist today? It's very clearly very different than when I started my career.

Yeah, do you feel like as part of your due diligence in finding out how to best wrangle LLMs that you will need to do a little bit of vibe coding? Do you feel like that's part of the—

I think so. I've done a little bit of it, and I think it is fascinating and empowering to be able to tackle areas which I know nothing about and I can now get traction on pretty easily. It's also scary because I'm writing code that I don't really understand. Where does it go from here?

But I think certainly it feels like LLMs kind of give you the ability to sort of be an intermediate programmer in any language or any tool with very little effort. And that's kind of exciting. That gives you the capability to do a lot of things you couldn't before, but once you get past that initial cool prototype, where does it go from there? I think that's an open question.

Yeah, the kind of next step. I guess the last thing I'm really curious about, which is kind of a total tangent, but is it true that you wrote a textbook on Shiny in exchange for a bicycle, a custom bicycle?

That is correct. Although it was more like I gave Joe Cheng, the author of Shiny, the gift of writing a book for him about Shiny because he—in exchange. Well, and then after the book was written, he was like, “Oh, can I build you a bike to say thanks?” So.

Yeah, I love that.

Yeah, but it was a mutual—I like writing books and he likes building bikes, so it worked out really well. We both got to do something we enjoyed and got something that we wouldn't have done ourselves out of it.

I feel like it helps a lot too that I don't know how many people in the world love writing books. To just drop in and write a book for someone about their thing is a pretty big stunt. You kickflipped over the Shiny docs, I feel like, basically.

Because you actually do have so many books, what do you like about it? Like, what?

I don't know, now I'm just in the habit of it, and so it's just easy to keep going with the habit. I think I do generally like this sort of tidying idea: how do you organize information in a way that makes sense and is elegant and helps people learn it better? So I think there's something I find intellectually satisfying about that.

And there's something nice about writing a book about someone else's things because you can just be like, “Oh, and this bit's not that good,” or “It's a little bit faffy to use.” Whereas when I write stuff about the tidyverse, I'm like, “Oh, I should fix that.” Yeah, so it's just nice, then I can just write the book about this thing as it is without having to worry about making it better as I go.

I mean, it's pretty wild. As I was preparing for this discussion, I did at some point try to figure out how many books you're writing right now or have written, and I do feel like it was pretty unclear. Do you have a sense for how many books you're writing right now? How many sticks are on the fire?

I mean, there's the third edition of the ggplot2 book, which is kind of on hold currently. I guess there's the tidyverse design principles, which is also on hold currently. And the R in Production book, which is what I'm trying to focus on, but I've mostly been pulled away into LLM stuff, so three.

Is there an LLM book cooking?

No. I think no. I do not want to write a book about LLMs. Well, maybe once I finish three other books, but.

I mean, but at the same time, I've written a lot of vignettes about LLMs for the ellmer package, so it's not a book, but there's still quite a lot of writing going on there.

Yeah, jeez.

The Test Set is a production of Posit PBC, an open source and enterprise tooling data science software company. This episode was produced in collaboration with branding and design agency Ají.

For more episodes, visit thetestset.co or find us on your favorite podcast platform.
