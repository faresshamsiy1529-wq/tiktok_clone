from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.video import Video
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.floatlayout import FloatLayout

VIDEOS = [
    ("https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4", "@user1", "Funny bunny"),
    ("https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ElephantsDream.mp4", "@user2", "Dream video"),
    ("https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4", "@user3", "Fire"),
]

class VideoCard(FloatLayout):
    def __init__(self, url, user, desc, **kwargs):
        super().__init__(**kwargs)
        self.likes = 0
        self.video = Video(source=url, state='play', options={'allow_stretch': True})
        self.add_widget(self.video)
        self.like_btn = Button(text="♥ 0", size_hint=(0.18,0.08), pos_hint={'right':0.98,'top':0.35}, background_color=(1,0,0,1))
        self.like_btn.bind(on_press=self.like)
        self.add_widget(self.like_btn)
        info = Label(text=f"{user}\n{desc}", size_hint=(0.7,0.12), pos_hint={'x':0.05,'y':0.05}, halign='left', font_size=18)
        info.bind(size=info.setter('text_size', info.size))
        self.add_widget(info)
    def like(self, btn):
        self.likes += 1
        btn.text = f"♥ {self.likes}"

class TikTokApp(App):
    def build(self):
        scroll = ScrollView(do_scroll_x=False)
        layout = BoxLayout(orientation='vertical', size_hint_y=None, spacing=10)
        layout.bind(minimum_height=layout.setter('height'))
        from kivy.core.window import Window
        h = Window.height
        for url, user, desc in VIDEOS:
            card = VideoCard(url, user, desc, size_hint=(1, None), height=h)
            layout.add_widget(card)
        scroll.add_widget(layout)
        return scroll

if __name__ == '__main__':
    TikTokApp().run()
