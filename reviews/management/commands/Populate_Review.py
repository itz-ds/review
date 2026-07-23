from reviews.models import Author,Category,Review
from django.core.management.base import BaseCommand
from typing import Any

class Command(BaseCommand):

    def handle(self, *args:Any, **option:Any):

        titles = [
            "The Shawshank Redemption",
            "The Death of Ivan Ilyich",
            "God of War Ragnarök",
            "Interstellar",
            "The Witcher 3: Wild Hunt",
            "Parasite",
            "Atomic Habits",
            "Red Dead Redemption 2",
            "The Hobbit",
            "Spider-Man 2",
            "Dune: Part Two",
            "1984",
            "Ghost of Tsushima",
            "Whiplash",
            "The Psychology of Money",
            "Elden Ring",
            "The Dark Knight",
            "To Kill a Mockingbird",
            "Hades",
            "The Little Prince",
        ]

        contents = [
            """The Shawshank Redemption is one of those rare films that becomes better with every viewing.
            The story begins inside a prison but slowly transforms into a powerful tale of hope and friendship.
            Tim Robbins delivers a calm and believable performance throughout the film.
            Morgan Freeman adds warmth and wisdom that perfectly balances the narrative.
            The pacing is slow, yet every scene serves a purpose and builds emotional depth.
            The cinematography captures both the darkness of prison life and the optimism of the characters.
            Thomas Newman's musical score beautifully complements the emotional moments.
            The ending is deeply satisfying and remains one of the greatest finales in cinema.
            Even after many years, the film continues to inspire audiences around the world.
            It is a masterpiece that deserves every bit of its legendary reputation.""",

            """The Death of Ivan Ilyich is a short novel with remarkable emotional depth.
            Leo Tolstoy explores the fear of death and the meaning of a life well lived.
            Ivan's gradual realization of his own mortality feels painfully realistic.
            The story avoids unnecessary drama and instead focuses on quiet psychological suffering.
            The supporting characters highlight society's indifference toward genuine human emotions.
            The writing is philosophical without becoming difficult to understand.
            Every chapter encourages the reader to reflect on personal priorities.
            Despite its serious subject, the novel is deeply compassionate.
            The ending offers a surprising sense of peace and acceptance.
            It is a timeless classic that rewards thoughtful readers.""",

            """God of War Ragnarök successfully continues Kratos' journey through Norse mythology.
            The relationship between Kratos and Atreus remains the emotional heart of the game.
            Combat is responsive, satisfying, and constantly introduces new mechanics.
            The environments are diverse and filled with rewarding exploration.
            Every major character receives meaningful development throughout the story.
            The soundtrack enhances both quiet emotional scenes and epic battles.
            The side quests are engaging and often tell memorable standalone stories.
            Visually the game is among the best available on modern consoles.
            The ending delivers an emotional payoff without feeling rushed.
            It is one of the strongest action adventure games released in recent years.""",

            """Interstellar combines emotional storytelling with ambitious scientific ideas.
            Christopher Nolan creates a believable vision of humanity's future.
            Matthew McConaughey gives one of the finest performances of his career.
            The father and daughter relationship provides the emotional foundation of the film.
            Hans Zimmer's music elevates nearly every important scene.
            The visual effects remain impressive years after release.
            Some scientific concepts require careful attention from the audience.
            Despite its long runtime, the movie rarely loses momentum.
            Its conclusion invites discussion and multiple interpretations.
            Interstellar remains one of the defining science fiction films of the century.""",

            """The Witcher 3: Wild Hunt sets a very high standard for open-world role-playing games.
            Every quest feels carefully written with meaningful choices.
            Geralt is a compelling protagonist whose personality grows throughout the adventure.
            The world is filled with memorable towns, forests, castles, and dangerous creatures.
            Combat is enjoyable once players master signs, potions, and sword techniques.
            The downloadable expansions are almost like entirely new games.
            Character interactions feel natural and emotionally engaging.
            Exploration consistently rewards curiosity with interesting discoveries.
            The soundtrack perfectly matches the atmosphere of each region.
            It remains one of the greatest RPGs ever created.""",

            """Parasite is a brilliantly crafted film that blends drama, suspense, and dark comedy.
            The story gradually unfolds without revealing its biggest surprises too early.
            Every character feels realistic and contributes to the overall narrative.
            The film explores social inequality through clever visual storytelling.
            Its cinematography is elegant, with every frame carefully composed.
            The performances from the entire cast are consistently outstanding.
            The pacing keeps viewers engaged from beginning to end.
            Several scenes leave a lasting emotional impact long after the credits roll.
            The unexpected twists make it a rewarding experience for first-time viewers.
            Parasite deserves its reputation as one of the finest films of modern cinema.""",

            """Atomic Habits presents practical advice that can be applied immediately.
            James Clear explains how tiny improvements lead to remarkable long-term results.
            The book focuses on building systems rather than chasing motivation.
            Real-world examples make every concept easy to understand.
            The writing style is clear, concise, and highly engaging.
            Each chapter introduces useful techniques that readers can implement daily.
            The ideas are supported by psychology and behavioral science.
            Instead of promising quick success, the book encourages consistency.
            Readers are reminded that lasting change comes from small daily actions.
            It is one of the most valuable self-improvement books available today.""",

            """Red Dead Redemption 2 delivers one of the richest open worlds ever created.
            Arthur Morgan is a memorable protagonist with impressive character development.
            The world feels alive because every town and wilderness area has unique activities.
            The attention to detail is extraordinary and rewards careful exploration.
            The story balances action with emotional moments that feel genuine.
            Side missions are meaningful and often equal the quality of the main story.
            The soundtrack enhances every important scene without becoming overwhelming.
            Graphically the game remains impressive even years after release.
            Its ending is emotional and stays with players long after completion.
            It stands as one of Rockstar Games' greatest achievements.""",

            """The Hobbit is an enjoyable fantasy adventure suitable for readers of all ages.
            Bilbo Baggins grows from an ordinary individual into a courageous hero.
            The journey introduces dragons, dwarves, elves, and countless magical creatures.
            Tolkien's world-building creates a believable and immersive fantasy setting.
            The writing combines humor, suspense, and heartfelt emotion.
            Every chapter introduces a new challenge that keeps readers interested.
            The novel encourages bravery, friendship, and curiosity.
            Although written decades ago, it remains fresh and entertaining.
            Its influence on modern fantasy literature cannot be overstated.
            The Hobbit is an excellent starting point for anyone new to Tolkien's works.""",

            """Marvel's Spider-Man 2 successfully expands everything that made its predecessor enjoyable.
            Swinging through New York City remains incredibly satisfying and fluid.
            Both Peter Parker and Miles Morales receive meaningful character development.
            Combat is fast-paced and introduces several exciting new abilities.
            The story balances superhero action with personal relationships.
            Boss battles are creative and visually spectacular.
            The game world encourages exploration through varied side activities.
            Voice acting and facial animations greatly improve emotional scenes.
            The soundtrack supports both intense action and quieter character moments.
            Spider-Man 2 is an outstanding superhero game that is enjoyable from start to finish.""",

            """Dune: Part Two successfully expands the world established in the first film.
            Every scene is visually breathtaking and filled with incredible attention to detail.
            Timothée Chalamet delivers a confident and emotional performance.
            The supporting cast adds depth to the political conflicts throughout the story.
            Hans Zimmer's soundtrack creates an unforgettable cinematic atmosphere.
            The action sequences are grand without becoming overwhelming.
            The film explores themes of power, destiny, and sacrifice.
            The pacing allows important character moments to shine.
            Its ending leaves audiences excited for the future of the series.
            Dune: Part Two is one of the finest science fiction films of recent years.""",

            """1984 remains one of the most influential dystopian novels ever written.
            George Orwell presents a frightening vision of a society controlled by surveillance.
            The novel encourages readers to question authority and propaganda.
            Every chapter builds a growing sense of fear and hopelessness.
            The central character feels believable despite impossible circumstances.
            The writing is straightforward while carrying profound ideas.
            Many concepts introduced in the novel remain relevant today.
            The emotional weight increases steadily toward the conclusion.
            It is both disturbing and intellectually rewarding.
            Every reader should experience this classic at least once.""",

            """Ghost of Tsushima captures the beauty of feudal Japan with remarkable artistry.
            The landscapes encourage players to explore every corner of the island.
            Combat is smooth and rewards patience and skill.
            Jin Sakai's journey raises interesting questions about honor and survival.
            The side missions introduce memorable supporting characters.
            Visual presentation is consistently stunning.
            The soundtrack perfectly complements peaceful exploration and dramatic battles.
            The game provides freedom without overwhelming the player.
            Its storytelling balances emotion with exciting action.
            Ghost of Tsushima is one of the best PlayStation exclusives.""",

            """Whiplash is an intense drama centered on music and personal ambition.
            Miles Teller and J.K. Simmons deliver unforgettable performances.
            The relationship between teacher and student drives every scene.
            The editing creates incredible tension during musical performances.
            The soundtrack plays an essential role throughout the story.
            The film asks difficult questions about success and sacrifice.
            Every rehearsal feels emotionally exhausting.
            The pacing never slows despite its simple premise.
            The ending is powerful and unforgettable.
            Whiplash is a masterpiece of modern filmmaking.""",

            """The Psychology of Money explains financial success through human behavior rather than mathematics.
            Morgan Housel uses engaging stories to illustrate important lessons.
            The writing is simple enough for beginners to understand.
            Readers learn why emotions influence financial decisions.
            The book emphasizes patience and long-term thinking.
            Every chapter introduces practical insights that remain useful.
            Complex topics are explained with clarity.
            The advice feels realistic instead of overly optimistic.
            It is a valuable resource for anyone interested in personal finance.
            The book encourages wiser financial habits rather than quick wealth.""",

            """Elden Ring combines exploration, combat, and mystery into an unforgettable adventure.
            Every region contains unique enemies and breathtaking landscapes.
            The freedom to explore creates a genuine sense of discovery.
            Boss encounters are challenging but highly rewarding.
            The environmental storytelling encourages players to piece together the lore.
            Character customization allows many different playstyles.
            The soundtrack enhances every important battle.
            The game rewards curiosity more than following a fixed path.
            Its world design sets a new benchmark for open-world RPGs.
            Elden Ring is a remarkable achievement in game design.""",

            """The Dark Knight remains one of the greatest superhero films ever made.
            Christian Bale portrays Batman with confidence and determination.
            Heath Ledger's Joker is both terrifying and fascinating.
            The film explores morality, justice, and chaos in meaningful ways.
            Action scenes are practical and visually impressive.
            The screenplay balances emotional depth with thrilling entertainment.
            Every supporting character contributes to the story.
            The pacing keeps the audience engaged throughout its runtime.
            Its influence can still be seen in modern comic book films.
            The Dark Knight is a timeless cinematic achievement.""",

            """To Kill a Mockingbird is a thoughtful novel about justice and compassion.
            Harper Lee presents difficult social issues through a child's perspective.
            Atticus Finch remains one of literature's most respected characters.
            The storytelling is both emotional and educational.
            Every chapter strengthens the themes of empathy and integrity.
            The writing style is elegant and approachable.
            Readers become deeply invested in the characters.
            The novel encourages reflection on fairness and prejudice.
            Its lessons remain relevant across generations.
            It deserves its place among the greatest novels ever written.""",

            """Hades redefines the roguelike genre with exceptional gameplay and storytelling.
            Every attempt to escape the underworld reveals new dialogue and character development.
            Combat is fast, satisfying, and highly responsive.
            The visual art style gives every location a unique identity.
            The soundtrack perfectly matches the pace of the action.
            Progression feels rewarding even after repeated failures.
            The relationships between characters add emotional depth.
            Weapon variety keeps every run fresh.
            The game is polished in nearly every aspect.
            Hades is one of the finest indie games ever created.""",

            """The Little Prince appears simple but contains profound philosophical ideas.
            Its gentle storytelling appeals to both children and adults.
            Each encounter introduces meaningful life lessons.
            The illustrations add charm to every chapter.
            The book explores friendship, imagination, and responsibility.
            Its language is simple yet emotionally powerful.
            Readers often discover new meanings with every rereading.
            The ending is touching without becoming sentimental.
            Few books communicate so much with so few words.
            The Little Prince remains one of the world's most beloved classics."""
        ]

        authors = [
            "Dinesh",
            "Vasanth",
            "Ragavan",
            "Venkatraj",
            "Prasath",
            "Prasath",
            "Dinesh",
            "Venkatraj",
            "Ragavan",
            "Vasanth",
            "Dinesh",
            "Ragavan",
            "Prasath",
            "Venkatraj",
            "Vasanth",
            "Dinesh",
            "Ragavan",
            "Prasath",
            "Venkatraj",
            "Vasanth"
        ]

        categories = [
             "Movie",
            "Book",
            "Game",
            "Movie",
            "Game",
            "Movie",
            "Book",
            "Game",
            "Book",
            "Game",
            "Movie",
            "Book",
            "Game",
            "Movie",
            "Book",
            "Game",
            "Movie",
            "Book",
            "Game",
            "Book",
        ]

        cover_urls=[
            "https://picsum.photos/seed/shawshank/600/400",
            "https://picsum.photos/seed/ivan/600/400",
            "https://picsum.photos/seed/gowr/600/400",
            "https://picsum.photos/seed/interstellar/600/400",
            "https://picsum.photos/seed/witcher3/600/400",
            "https://picsum.photos/seed/parasite/600/400",
            "https://picsum.photos/seed/atomichabits/600/400",
            "https://picsum.photos/seed/rdr2/600/400",
            "https://picsum.photos/seed/hobbit/600/400",
            "https://picsum.photos/seed/spiderman2/600/400",
            "https://picsum.photos/seed/dune2/600/400",
            "https://picsum.photos/seed/1984/600/400",
            "https://picsum.photos/seed/tsushima/600/400",
            "https://picsum.photos/seed/whiplash/600/400",
            "https://picsum.photos/seed/psychologymoney/600/400",
            "https://picsum.photos/seed/eldenring/600/400",
            "https://picsum.photos/seed/darkknight/600/400",
            "https://picsum.photos/seed/mockingbird/600/400",
            "https://picsum.photos/seed/hades/600/400",
            "https://picsum.photos/seed/littleprince/600/400",
        ]

        published_on = [
            "2026-01-15",
            "2025-02-08",
            "2026-03-22",
            "2025-05-11",
            "2026-06-19",
            "2025-07-04",
            "2025-07-18",
            "2025-08-09",
            "2025-08-27",
            "2025-09-12",
            "2025-09-25",
            "2025-10-02",
            "2025-10-08",
            "2025-10-15",
            "2025-10-22",
            "2025-11-01",
            "2025-11-10",
            "2025-11-18",
            "2025-11-26",
            "2025-12-05",
        ]

        for title, content, author, category, cover, date in zip(
            titles,
            contents,
            authors,
            categories,
            cover_urls,
            published_on
        ):
            post_by = Author.objects.get(name=author)
            content_category = Category.objects.get(name=category)
            Review.objects.create(
                title = title,
                content = content,
                post_by = post_by,
                category = content_category,
                cover_url = cover,
                published_on = date
            )
        
        self.stdout.write(
            self.style.SUCCESS(
                'Completed!'
            )
        )