import sys, os, traceback
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QFileDialog, QMessageBox
from player import Ui_Player
from settings import Ui_Form
from pygame import mixer
from mutagen import File
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import QPropertyAnimation, QEasingCurve, QTimer, QPoint, QRect, QSequentialAnimationGroup, QParallelAnimationGroup
from PyQt5 import Qt
from random import choice

def handle_exception(exc_type, exc_value, exc_traceback):
    # 打印回溯信息
    traceback.print_tb(exc_traceback)

    # 执行默认的异常处理
    sys.__excepthook__(exc_type, exc_value, exc_traceback)

# 设置自定义的异常处理函数
sys.excepthook = handle_exception

# 初始化混音器
mixer.init()

class Player(QMainWindow, Ui_Player):
   def __init__(self, parent=None):
       super(Player, self).__init__(parent)
       self.setupUi(self)
       self.folderName = ""
       self.music_files = ["mp3", "flac", "ogg", "wav", "midi"]
       self.timer = QTimer(self)

       self.settings_manager = SettingsManager()
        
        # 应用初始设置
       self.apply_settings()
       
       # 连接信号
       self.new_path.clicked.connect(self.select_new_path)
       self.songs_list.itemClicked.connect(lambda: self.load_new_music(True))
       self.play.clicked.connect(self.play_and_pause)
       self.volumn.sliderMoved.connect(self.volumn_control)
       self.last_song.clicked.connect(self.to_last_song)
       self.next_song.clicked.connect(self.to_next_song)

   def anims_1(self):
       self.anim_group = QParallelAnimationGroup()
       
       #songs_list
       a1 = QPropertyAnimation(self.songs_list, b'pos')
       a1.setDuration(1000)
       a1.setEasingCurve(QEasingCurve.OutCubic)  # 减速曲线  
       a1.setStartValue(QPoint(-800,40))
       a1.setEndValue(QPoint(10,40))
       a1.start()
       #path_lab
       a2 = QPropertyAnimation(self.path_lab, b'pos')
       a2.setEasingCurve(QEasingCurve.OutCubic)
       a2.setStartValue(QPoint(-100,10))
       a2.setEndValue(QPoint(10,10))
       a2.start()

       self.anim_group.addAnimation(a1)
       self.anim_group.addAnimation(a2)
       self.anim_group.start()

   def anims_2(self):
       self.anim_group_2 = QParallelAnimationGroup()
       
       #new_path
       a4 = QPropertyAnimation(self.new_path, b'pos')
       a4.setDuration(1000)
       a4.setEasingCurve(QEasingCurve.OutCubic)  # 减速曲线  
       a4.setStartValue(QPoint(-200,430))
       a4.setEndValue(QPoint(10,430))
       
       #播放模式控件
       a5 = QPropertyAnimation(self.single_song, b'pos')
       a5.setEasingCurve(QEasingCurve.OutCubic)
       a5.setDuration(800)
       a5.setStartValue(QPoint(190,590))
       a5.setEndValue(QPoint(190,445))

       a6 = QPropertyAnimation(self.list_loop, b'pos')
       a6.setEasingCurve(QEasingCurve.OutCubic)
       a6.setDuration(800)
       a6.setStartValue(QPoint(190,630))
       a6.setEndValue(QPoint(190,475))
       
       a7 = QPropertyAnimation(self.random_play, b'pos')
       a7.setEasingCurve(QEasingCurve.OutCubic)
       a7.setDuration(800)
       a7.setStartValue(QPoint(190,670))
       a7.setEndValue(QPoint(190,505))

       a8 = QPropertyAnimation(self.settings, b'pos')
       a8.setEasingCurve(QEasingCurve.OutCubic)
       a8.setDuration(800)
       a8.setStartValue(QPoint(300,710))
       a8.setEndValue(QPoint(300,430))

       a9 = QPropertyAnimation(self.volumn, b'pos')
       a9.setEasingCurve(QEasingCurve.OutCubic)
       a9.setStartValue(QPoint(300,590))
       a9.setEndValue(QPoint(300,490))

       self.anim_group_2.addAnimation(a4)
       self.anim_group_2.addAnimation(a5)
       self.anim_group_2.addAnimation(a6)
       self.anim_group_2.addAnimation(a7)
       self.anim_group_2.addAnimation(a8)
       self.anim_group_2.addAnimation(a9)
    
       
       self.anim_group_2.start()

   def anims_3(self):
       self.anim_group_3 = QParallelAnimationGroup()
       
       #new_path
       a10 = QPropertyAnimation(self.play, b'pos')
       a10.setEasingCurve(QEasingCurve.OutCubic)
       a10.setDuration(1200)
       a10.setEasingCurve(QEasingCurve.OutCubic)  # 减速曲线  
       a10.setStartValue(QPoint(860,560))
       a10.setEndValue(QPoint(860,480))
       
       #播放模式控件
       a11 = QPropertyAnimation(self.last_song, b'pos')
       a11.setEasingCurve(QEasingCurve.OutCubic)
       a11.setStartValue(QPoint(760,560))
       a11.setEndValue(QPoint(760,480))

       a12 = QPropertyAnimation(self.next_song, b'pos')
       a12.setEasingCurve(QEasingCurve.OutCubic)
       a12.setStartValue(QPoint(990,560))
       a12.setEndValue(QPoint(990,480))

       self.anim_group_3.addAnimation(a10)
       self.anim_group_3.addAnimation(a11)
       self.anim_group_3.addAnimation(a12)
    
       
       self.anim_group_3.start()

   def anims_4(self):
       self.anim_group_4 = QParallelAnimationGroup()
       
       #new_path
       a13 = QPropertyAnimation(self.song_name, b'pos')
       a13.setEasingCurve(QEasingCurve.OutCubic)
       a13.setDuration(800)
       a13.setEasingCurve(QEasingCurve.OutCubic)  # 减速曲线  
       a13.setStartValue(QPoint(1200,5))
       a13.setEndValue(QPoint(741,5))
       
       #播放模式控件
       a14 = QPropertyAnimation(self.author, b'pos')
       a14.setEasingCurve(QEasingCurve.OutCubic)
       a14.setDuration(600)
       a14.setStartValue(QPoint(1200,50))
       a14.setEndValue(QPoint(740,50))

       a15 = QPropertyAnimation(self.cover, b'pos')
       a15.setEasingCurve(QEasingCurve.OutCubic)
       a15.setDuration(450)
       a15.setStartValue(QPoint(860,90))
       a15.setEndValue(QPoint(740,90))

       a16 = QPropertyAnimation(self.progress_num, b'pos')
       a16.setEasingCurve(QEasingCurve.OutCubic)
       a16.setDuration(700)
       a16.setStartValue(QPoint(1800,420))
       a16.setEndValue(QPoint(740,420))

       a17 = QPropertyAnimation(self.progress, b'pos')
       a17.setEasingCurve(QEasingCurve.OutCubic)
       a17.setDuration(700)
       a17.setStartValue(QPoint(1800,450))
       a17.setEndValue(QPoint(740,450))

       self.anim_group_4.addAnimation(a13)
       self.anim_group_4.addAnimation(a14)
       self.anim_group_4.addAnimation(a15)
       self.anim_group_4.addAnimation(a16)
       self.anim_group_4.addAnimation(a17)

       self.anim_group_4.start()

   def main_anim(self, status):
        # 获取屏幕尺寸和窗口尺寸
        screen_geometry = QApplication.primaryScreen().availableGeometry()
        window_geometry = self.geometry()
        
        # 计算起始位置（屏幕上方之外）和结束位置（屏幕中央）
        start_pos = QPoint(
            (screen_geometry.width() - window_geometry.width()) // 2,
            -window_geometry.height() - 100
        )
        end_pos = QPoint(
            (screen_geometry.width() - window_geometry.width()) // 2,
            (screen_geometry.height() - window_geometry.height()) // 2
        )
        
        # 设置窗口初始位置
        self.move(start_pos)

        if status: 
            # 创建位置动画
            self.anim = QPropertyAnimation(self, b"pos")
            self.anim.setDuration(800)
            self.anim.setStartValue(start_pos)
            self.anim.setEndValue(end_pos)
            self.anim.setEasingCurve(QEasingCurve.OutCubic)  # 减速曲线
            self.anim.finished.connect(self.anims_group)
            self.songs_list.move(-800,40)
            self.path_lab.move(-100,10)
            self.new_path.move(-200,430)
            self.single_song.move(190,580)
            self.list_loop.move(190,580)
            self.random_play.move(190,580)
            self.settings.move(300,580)
            self.volumn.move(300,580)
            self.play.move(860,560)
            self.last_song.move(760,560)
            self.next_song.move(990,560)
            self.song_name.move(1200,5)
            self.author.move(1200,50)
            self.cover.move(860,90)
            self.progress_num.move(1200,420)
            self.progress.move(1200,450)
            
            # 启动动画
            self.anim.start()
               
   def apply_settings(self):
        settings = self.settings_manager.current_settings
        qss = QSSGenerator.generate_qss(settings)
        self.setStyleSheet(qss)
        
        # 设置背景图片
        if settings['bg_pic'] and os.path.exists(settings['bg_pic']):
            self.setStyleSheet(self.styleSheet() + f"""
            QMainWindow {{
                background-image: url({settings['bg_pic']});
                background-repeat: no-repeat;
                background-position: center;
                background-attachment: fixed;
            }}
            """)
       
   def extract_music_metadata(self, file_path):
              """
              提取音乐文件的元数据信息
              返回：歌曲名、艺术家、专辑、封面图片数据
              """
              try:
                  # 使用mutagen打开文件
                  audio = File(file_path)
                  
                  if audio is None:
                      return None, None, None, None
                  
                  # 提取基本信息
                  self.title = None
                  artist = None 
                  album = None
                  cover_data = None
                  
                  # 处理不同格式的文件
                  if hasattr(audio, 'tags'):
                      # MP3文件 (ID3标签)
                      if hasattr(audio, 'tags') and audio.tags:
                          if 'TIT2' in audio.tags:
                              self.title = str(audio.tags['TIT2'])
                          elif 'self.title' in audio.tags:
                              self.title = str(audio.tags['self.title'])
                          
                          if 'TPE1' in audio.tags:
                              artist = str(audio.tags['TPE1'])
                          elif 'ARTIST' in audio.tags:
                              artist = str(audio.tags['ARTIST'])
                          
                          if 'TALB' in audio.tags:
                              album = str(audio.tags['TALB'])
                          elif 'ALBUM' in audio.tags:
                              album = str(audio.tags['ALBUM'])
                          
                          # 提取封面图片
                          if 'APIC:' in audio.tags:
                              cover_data = audio.tags['APIC:'].data
                          elif 'covr' in audio.tags:
                              cover_data = audio.tags['covr'][0]
                      
                      # FLAC文件
                      elif hasattr(audio, 'pictures') and audio.pictures:
                          cover_data = audio.pictures[0].data
                      
                  # 如果从元数据中没获取到标题，使用文件名（不含扩展名）
                  if not self.title:
                      self.title = os.path.splitext(os.path.basename(file_path))[0]
                  
                  return self.title, artist, album, cover_data
                  
              except Exception as e:
                  # 出错时至少返回文件名作为标题
                  self.title = os.path.splitext(os.path.basename(file_path))[0]
                  return self.title, None, None, None

   def display_cover_image(self, cover_data):
              #显示封面图片到QLabel
              try:
                  if cover_data:
                      # 将字节数据转换为QPixmap
                      pixmap = QPixmap()
                      pixmap.loadFromData(cover_data)
                      
                      # 缩放图片以适应QLabel大小，保持比例
                      scaled_pixmap = pixmap.scaled(
                          self.cover.width(), 
                          self.cover.height(),
                          aspectRatioMode=1
                      )
                      self.cover.setPixmap(scaled_pixmap)
                  else:
                      # 没有封面图片时清空显示
                      self.cover.clear()
              except Exception as e:
                  self.cover.clear()

   def select_new_path(self):
                 self.folderName = QFileDialog.getExistingDirectory(self, "选择文件夹")  # 使用self作为父窗口

                 try:
                           mixer.stop() #导入新路径时停止播放，防止播放列表异常
                 except:
                           pass
                 
                 # 检查用户是否取消了选择
                 if not self.folderName:
                     return  # 不需要返回值
             
                 self.path_lab.setText(f"当前路径：{self.folderName}")
                 self.songs_list.clear()
                                          
                 items = os.listdir(self.folderName)
                 self.songs_loaded = []
                     
                 for item in items:
                           if '.' not in item:
                                     continue
                           else:
                                            file_extension = item.split('.')[-1]  # 使用 -1 获取最后一个扩展名
                                            if file_extension.lower() in self.music_files:  # 转换为小写比较
                                                         self.songs_list.addItem(item)
                                                         self.songs_loaded.append(item)
                 self.anims_1()                

   def load_new_music(self,auto):
              try:
                        mixer.stop()  #加载新音乐后先停止播放
              except:
                        pass

              if auto:     
                        selectedSong = self.songs_list.currentItem() #获取选中的曲子
                        self.s_song_name = selectedSong.text()
              elif auto == False:
                        idx = self.songs_loaded.index(self.s_song_name)
                        try:
                                  self.s_song_name = self.songs_loaded[idx+1]
                        except IndexError:
                                  self.s_song_name = self.songs_loaded[0]
              elif auto == None:
                        self.s_song_name = choice(self.songs_loaded)
              elif auto == "User":
                  pass
              selected_path = f"{self.folderName}\\{self.s_song_name}"
              mixer.music.load(selected_path) #
              mixer.music.play()

              # 提取并显示元数据
              self.title, artist, album, cover_data = self.extract_music_metadata(selected_path)
              
              # 更新界面显示
              if self.title:
                  self.song_name.setText(self.title)
              else:
                  self.song_name.setText(self.s_song_name)
              if artist:
                  self.author.setText(artist)
              else:
                  self.author.setText("未知艺术家")              
              # 显示封面图片
              self.display_cover_image(cover_data)
              sound = mixer.Sound(selected_path)
                            
              total_length = int(sound.get_length() * 1000)  #总进度
              self.progress.setMaximum(total_length)  #设置进度条最大值
              total_length = total_length // 1000
              
              use_total_length = total_length   #格式化进度
              total_minutes = use_total_length // 60
              total_seconds = use_total_length - total_minutes*60

              self.progress_num.setText(f"00:00 | {total_minutes:02d}:{total_seconds:02d}") #显示最大进度

              minutes = 0
              seconds = 0
              self.progress.setValue(0)

              def progress_change():
                        if mixer.music.get_busy():
                                  music_pro = self.progress.value()
                                  s = music_pro * 1000
                                  mixer.music.set_pos(float(s))
                                  format_music_pro = music_pro // 1000
                                  minutes = format_music_pro // 60
                                  seconds = format_music_pro - minutes*60
                                  self.progress_num.setText(f"{minutes:02d}:{seconds:02d} / {total_minutes:02d}:{total_seconds:02d}")
                                  self.progress.setValue(music_pro)

              def end_event():
                        self.timer.stop()
                        mixer.stop()
                        if self.single_song.isChecked() == True:
                                  self.load_new_music(auto="User")
                                  self.anims_4()
                        elif self.list_loop.isChecked() == True:
                                  self.load_new_music(auto=False)
                                  self.anims_4()
                        elif self.random_play.isChecked() == True:
                                  self.load_new_music(auto=None)
                                  self.anims_4()
              
              def update_pro():
                        if not mixer.music.get_busy():
                                  end_event()
                        else:
                                  music_pro = mixer.music.get_pos()
                                  format_music_pro = music_pro // 1000
                                  minutes = format_music_pro // 60
                                  seconds = format_music_pro - minutes*60
                                  self.progress_num.setText(f"{minutes:02d}:{seconds:02d} / {total_minutes:02d}:{total_seconds:02d}")
                                  self.progress.setValue(music_pro)
                                  
              self.progress.sliderReleased.connect(progress_change)
              self.timer.timeout.connect(update_pro)
              self.timer.start(1000)
              self.play.setText("暂停")
              self.anims_4()

   def play_and_pause(self):
          if mixer.music.get_busy():
                    mixer.music.pause()
                    self.timer.stop()
                    self.play.setText("播放")
          else:
                    mixer.music.unpause()
                    self.timer.start(1000)
                    self.play.setText("暂停")

   def volumn_control(self):
             set_vol = self.volumn.value()
             mixer.music.set_volume(set_vol/100)
             self.volumn_var.setText(str(set_vol))

   def to_last_song(self):
                idx = self.songs_loaded.index(self.s_song_name)
                try:
                            self.s_song_name = self.songs_loaded[idx-1]
                except IndexError:
                            self.s_song_name = self.songs_loaded[len(self.songs_loaded)-1]
                self.timer.stop()
                self.load_new_music(auto="User")

   def to_next_song(self):
                idx = self.songs_loaded.index(self.s_song_name)
                try:
                            self.s_song_name = self.songs_loaded[idx+1]
                except IndexError:
                            self.s_song_name = self.songs_loaded[0]
                self.timer.stop()
                self.load_new_music(auto="User")
                
   def anims_group(self):
        self.anims_1()
        self.anims_2()
        self.anims_3()
        self.anims_4()  

# 美化部分！！！
                    
import pickle

class SettingsManager:
    def __init__(self):
        self.settings_file = "player_settings.pkl"
        self.default_settings = {
            "text_color": [255, 255, 255],  # 白色
            "bg_pic": "",
            "btn_color": [70, 130, 180],    # 钢蓝色
            "btn_style": "round",
            "font": "微软雅黑",
            "bg_opacity": 0.6,              # 背景透明度
            "glow_effect": False,           # 发光效果
            "gradient_btn": True            # 渐变按钮
        }
        self.current_settings = self.load_settings()
    
    def load_settings(self):
        if os.path.exists(self.settings_file):
            try:
                with open(self.settings_file, 'rb') as f:
                    return pickle.load(f)
            except:
                return self.default_settings.copy()
        return self.default_settings.copy()
    
    def save_settings(self):
        with open(self.settings_file, 'wb') as f:
            pickle.dump(self.current_settings, f)

class QSSGenerator:
    @staticmethod
    def generate_qss(settings):
        # 直接从设置中获取颜色值（整数列表）
        text_color = settings['text_color']  # 例如 [255, 255, 255]
        btn_color = settings['btn_color']    # 例如 [70, 130, 180]
        
        # 计算按钮的悬停颜色和按下颜色（使用整数计算）
        btn_hover = [min(c + 20, 255) for c in btn_color]
        btn_pressed = [max(c - 40, 0) for c in btn_color]
        btn_light = [max(c - 20, 0) for c in btn_color]
        
        # 转换为QSS格式的颜色字符串
        text_color_str = f"rgb({text_color[0]}, {text_color[1]}, {text_color[2]})"
        btn_color_str = f"rgb({btn_color[0]}, {btn_color[1]}, {btn_color[2]})"
        btn_hover_str = f"rgb({btn_hover[0]}, {btn_hover[1]}, {btn_hover[2]})"
        btn_pressed_str = f"rgb({btn_pressed[0]}, {btn_pressed[1]}, {btn_pressed[2]})"
        btn_light_str = f"rgb({btn_light[0]}, {btn_light[1]}, {btn_light[2]})"
        
        # 基础样式
        base_style = f"""
        QMainWindow, QWidget {{
            font-family: '{settings['font']}';
            color: {text_color_str};
        }}
        """
        
        # 按钮样式
        if settings['btn_style'] == 'round':
            btn_style = f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {btn_light_str},
                    stop:1 {btn_color_str});
                border-radius: 15px;
                padding: 8px;
                color: white;
                font-weight: bold;
                border: 2px solid rgba(255,255,255,0.3);
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {btn_hover_str},
                    stop:1 {btn_color_str});
                border: 2px solid rgba(255,255,255,0.6);
            }}
            QPushButton:pressed {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {btn_pressed_str},
                    stop:1 {btn_light_str});
            }}
            """
        else:
            btn_style = f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {btn_light_str},
                    stop:1 {btn_color_str});
                border-radius: 0px;
                padding: 8px;
                color: white;
                font-weight: bold;
                border: 2px solid rgba(255,255,255,0.3);
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {btn_hover_str},
                    stop:1 {btn_color_str});
            }}
            QPushButton:pressed {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {btn_pressed_str},
                    stop:1 {btn_light_str});
            }}
            """
        
        # 发光文字效果
        if settings.get('glow_effect', False):
            text_style = f"""
            QLabel {{
                color: {text_color_str};
                text-shadow: 0px 0px 10px rgba(0,120,50,0.7);
            }}
            """
        else:
            text_style = f"QLabel {{ color: {text_color_str}; }}"
        
        return base_style + btn_style + text_style


class Settings(QWidget, Ui_Form):
    def __init__(self, parent=None):
        super(Settings, self).__init__(parent)
        self.setupUi(self)
        self.settings_manager = SettingsManager()
        self.parent = parent
        
        # 加载当前设置
        self.load_current_settings()
        
        # 连接信号
        self.font_select.clicked.connect(self.select_font)
        self.pic_select.clicked.connect(self.select_background)
        self.save_2.clicked.connect(self.save_settings)
    
    def load_current_settings(self):
        settings = self.settings_manager.current_settings
        # 更新UI显示当前设置
        self.text_col_input.setText(f"{settings['text_color'][0]},{settings['text_color'][1]},{settings['text_color'][2]}")
        self.btn_col_input.setText(f"{settings['btn_color'][0]},{settings['btn_color'][1]},{settings['btn_color'][2]}")
        
        if settings['btn_style'] == 'round':
            self.round.setChecked(True)
        else:
            self.square.setChecked(True)
    
    def select_font(self):
        from PyQt5.QtWidgets import QFontDialog
        font, ok = QFontDialog.getFont()
        if ok:
            self.settings_manager.current_settings['font'] = font.family()
    
    def select_background(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "选择背景图片", "", "图片文件 (*.png *.jpg *.jpeg *.bmp)"
        )
        if file_name:
            self.settings_manager.current_settings['bg_pic'] = file_name
    
    def save_settings(self):
        # 解析颜色输入
        try:
            text_color = [int(x.strip()) for x in self.text_col_input.text().split(',')]
            btn_color = [int(x.strip()) for x in self.btn_col_input.text().split(',')]
            
            self.settings_manager.current_settings.update({
                'text_color': text_color,
                'btn_color': btn_color,
                'btn_style': 'round' if self.round.isChecked() else 'square'
            })
            
            self.settings_manager.save_settings()
            
            # 通知主窗口更新样式
            global player_win
            settings_manager = SettingsManager()
            settings = settings_manager.current_settings
            qss = QSSGenerator.generate_qss(settings)
            player_win.setStyleSheet(qss)

            
            QMessageBox.information(self, "成功", "设置已保存！")
            self.close()
            
        except Exception as e:
            QMessageBox.warning(self, "错误", f"颜色格式错误: {e}")
        
if __name__ == '__main__':
    app = QApplication(sys.argv)
    player_win = Player()
    player_win.show()
    settings_win = Settings()
    settings_manager = SettingsManager()
    settings = settings_manager.current_settings
    qss = QSSGenerator.generate_qss(settings)
    settings_win.setStyleSheet(qss)
    player_win.settings.clicked.connect(settings_win.show)
    player_win.main_anim(True)
    sys.exit(app.exec_())
