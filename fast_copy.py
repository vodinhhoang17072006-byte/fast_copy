import wx
import os

class FastCopyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(FastCopyFrame, self).__init__(parent, title=title, size=(600, 450))

        self.selected_paths = []

        self.panel = wx.Panel(self)

        main_sizer = wx.BoxSizer(wx.VERTICAL)

        lbl_list = wx.StaticText(self.panel, label="Selected Items:")
        main_sizer.Add(lbl_list, 0, wx.ALL, 5)

        self.list_box = wx.ListBox(self.panel, style=wx.LB_EXTENDED)
        main_sizer.Add(self.list_box, 1, wx.EXPAND | wx.ALL, 5)

        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)

        self.btn_add_files = wx.Button(self.panel, label="Add Files")
        self.btn_add_files.Bind(wx.EVT_BUTTON, self.on_add_files)
        btn_sizer.Add(self.btn_add_files, 0, wx.ALL, 5)

        self.btn_add_folder = wx.Button(self.panel, label="Add Folder")
        self.btn_add_folder.Bind(wx.EVT_BUTTON, self.on_add_folder)
        btn_sizer.Add(self.btn_add_folder, 0, wx.ALL, 5)

        self.btn_remove = wx.Button(self.panel, label="Remove Selected")
        self.btn_remove.Bind(wx.EVT_BUTTON, self.on_remove_selected)
        btn_sizer.Add(self.btn_remove, 0, wx.ALL, 5)

        self.btn_clear = wx.Button(self.panel, label="Clear All")
        self.btn_clear.Bind(wx.EVT_BUTTON, self.on_clear_all)
        btn_sizer.Add(self.btn_clear, 0, wx.ALL, 5)

        main_sizer.Add(btn_sizer, 0, wx.ALIGN_CENTER)

        self.btn_copy = wx.Button(self.panel, label="COPY TO CLIPBOARD")
        font = self.btn_copy.GetFont()
        font.SetWeight(wx.FONTWEIGHT_BOLD)
        self.btn_copy.SetFont(font)
        
        self.btn_copy.Bind(wx.EVT_BUTTON, self.on_copy_to_clipboard)
        main_sizer.Add(self.btn_copy, 0, wx.EXPAND | wx.ALL, 10)

        self.CreateStatusBar()
        self.SetStatusText("Ready")

        self.panel.SetSizer(main_sizer)
        
        self.Centre()
        self.Show()

    def on_add_files(self, event):
        with wx.FileDialog(self, "Select Files", style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST | wx.FD_MULTIPLE) as fileDialog:
            if fileDialog.ShowModal() == wx.ID_CANCEL:
                return
            
            paths = fileDialog.GetPaths()
            count = 0
            for path in paths:
                if path not in self.selected_paths:
                    self.selected_paths.append(path)
                    self.list_box.Append(path)
                    count += 1
            
            self.SetStatusText(f"Added {count} files.")

    def on_add_folder(self, event):
        with wx.DirDialog(self, "Select Folder", style=wx.DD_DEFAULT_STYLE | wx.DD_DIR_MUST_EXIST) as dirDialog:
            if dirDialog.ShowModal() == wx.ID_CANCEL:
                return
            
            path = dirDialog.GetPath()
            if path not in self.selected_paths:
                self.selected_paths.append(path)
                self.list_box.Append(path)
                self.SetStatusText("Added folder.")
            else:
                self.SetStatusText("Folder already in list.")

    def on_remove_selected(self, event):
        selections = self.list_box.GetSelections()
        if not selections:
            return

        for index in reversed(selections):
            path_to_remove = self.list_box.GetString(index)
            self.list_box.Delete(index)
            if path_to_remove in self.selected_paths:
                self.selected_paths.remove(path_to_remove)
        
        self.SetStatusText("Removed selected items.")
        wx.MessageBox("Removed selected items.", "Success", wx.OK | wx.ICON_INFORMATION)

    def on_clear_all(self, event):
        self.list_box.Clear()
        self.selected_paths = []
        self.SetStatusText("List cleared.")
        wx.MessageBox("List cleared.", "Success", wx.OK | wx.ICON_INFORMATION)

    def on_copy_to_clipboard(self, event):
        """Copy danh sách file/folder vào Clipboard hệ thống"""
        if not self.selected_paths:
            wx.MessageBox("The list is empty. Please add files or folders first.", "Info", wx.OK | wx.ICON_INFORMATION)
            return

        file_data = wx.FileDataObject()
        
        for path in self.selected_paths:
            file_data.AddFile(path)

        if wx.TheClipboard.Open():
            wx.TheClipboard.SetData(file_data)
            wx.TheClipboard.Close()
            
            msg = f"Copied {len(self.selected_paths)} items to clipboard successfully!"
            self.SetStatusText("Copy successful.")
            wx.MessageBox(msg, "Success", wx.OK | wx.ICON_INFORMATION)
        else:
            wx.MessageBox("Could not open clipboard.", "Error", wx.OK | wx.ICON_ERROR)

if __name__ == "__main__":
    app = wx.App()
    frame = FastCopyFrame(None, "Fast Copy")
    app.MainLoop()