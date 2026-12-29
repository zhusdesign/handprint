<template>
	<view class="container">
		<!-- 顶部部分 -->
		<view class="header">
			<!-- 左上角图标 -->
			<image src="/static/1.png" class="cube-image top-left"></image>

			<!-- 中心部分 -->
			<view class="title-section">
				<text class="title">Handprint</text>
			</view>

			<!-- 右上角 Instruction 按钮 -->
			<label class="instruction" @click="showInstructions">Instruction</label>

			<!-- 左下角大图标 -->
			<image src="/static/2.png" class="cube-image large-cube bottom-left"></image>

			<!-- 右下角图标 -->
			<image src="/static/3.png" class="cube-image bottom-right"></image>
		</view>

		<!-- 数据收集部分 -->
		<view class="section">
			<text class="section-title">Data Collection</text>
			<button class="action-button" @click="startRecord">Start Record</button>
			<button class="action-button" @click="stopRecord">Stop Record</button>
		</view>

		<!-- 数据处理部分 -->
		<view class="section">
			<text class="section-title">Data Process</text>
			<button class="action-button" @click="uploadData">Upload Data</button>
			<button class="action-button" @click="generateExcel">Download Excel</button>
			<button class="action-button" @click="shareLink">Share Link</button>
		</view>

		<!-- 底部声明部分 -->
		<view class="footer">
			<text class="declaration-title">Declaration:</text>
			<text class="declaration-content">
				This APP is open source. Welcome to use it for free, except for commercial activities.
			</text>
			<text class="declaration-content">
				If there is a need, please feel free to contact me.
			</text>
			<text class="contact">Contact: ethanzhu428@gmail.com</text>
			<text class="version">© ShenXu Zhu V.1.0</text>
		</view>
		 <!-- 条件渲染 Instruction 组件 -->
    <Instructions v-if="showInstructionComponent" @close="showInstructionComponent = false"></Instructions>
	</view>
</template>

<script>
import * as XLSX from 'xlsx';
import Instructions from './InstructionModal.vue';
import { API_BASE_URL } from '../../config.js';
export default {
	 components: {
	    Instructions
	  },
  data() {
    return {
      origin: null, // 初始位置
      coordinates: [], // 记录的坐标列表
      recording: false ,// 是否正在记录
	  showInstructionComponent: false
    };
  },
  methods: {
	 showInstructions() {
	       this.showInstructionComponent = true;
	     },
    startRecord() {
      this.origin = { x: 0, y: 0, z: 0 }; // 假设原点为（0, 0, 0）
      this.coordinates = [];
      this.recording = true;

      // 开始监听加速度计数据
      uni.onAccelerometerChange((res) => {
        if (this.recording) {
          const position = this.calculatePosition(res);
          this.coordinates.push(position);
        }
      });

      // 显示提示，告知用户开始记录
      uni.showToast({
        title: 'Recording started',
        icon: 'success'
      });
    },
	uploadData() {
	  if (this.coordinates.length === 0) {
	    uni.showToast({
	      title: 'No data to upload',
	      icon: 'none'
	    });
	    return;
	  }
	
	  // 发送数据到服务器
	  uni.request({
	    url: `${API_BASE_URL}/api/upload`, // 服务器地址见 config.js
	    method: 'POST',
	    data: {
	      coordinates: this.coordinates
	    },
	    success: (res) => {
	      uni.showToast({
	        title: res.data.message,
	        icon: 'success'
	      });
	    },
	    fail: (err) => {
	      this.showError(err);
	    }
	  });
	},

    stopRecord() {
      this.recording = false;
      uni.stopAccelerometer();

      // 显示记录的位置信息
      const coordinateText = this.coordinates.map((coord, index) => 
        `${index + 1}. X: ${coord.x}, Y: ${coord.z}, Z: ${coord.y}`
      ).join('\n');

      uni.showModal({
        title: 'Recording Stopped',
        content: `Recorded Data:\n${coordinateText}`,
        showCancel: false
      });
    },
    calculatePosition(res) {
      // 调整数值范围并交换Y轴和Z轴
      const deltaX = (res.x - this.origin.x);
      const deltaZ = (res.z - this.origin.z); // 将Y轴的数据作为Z轴
      const deltaY = (res.y - this.origin.y); // 将Z轴的数据作为Y轴
      return {
        x: deltaX.toFixed(2),
        y: deltaY.toFixed(2),
        z: deltaZ.toFixed(2),
      };
    },
generateExcel() {
   try {
       if (this.coordinates.length === 0) {
         uni.showToast({
           title: 'No data to export',
           icon: 'none'
         });
         return;
       }
   
       // 生成 CSV 数据
       let csvContent = "X,Y,Z\n"; // CSV表头
       this.coordinates.forEach(coord => {
         csvContent += `${coord.x},${coord.y},${coord.z}\n`;
       });
   
       // 保存 CSV 文件到下载目录
       this.saveAsCSVFile(csvContent);
     } catch (err) {
       this.showError(err);
     }
   },
  saveAsCSVFile(content) {
    const fileName = 'coordinates.csv';
    const filePath = `_downloads/${fileName}`; // 保存路径为下载目录
  
    // 使用 plus.io 进行文件保存
    plus.io.resolveLocalFileSystemURL('_downloads/', (dirEntry) => {
      dirEntry.getFile(fileName, { create: true }, (fileEntry) => {
        fileEntry.createWriter((writer) => {
          writer.onwrite = () => {
            // 写入完成后弹出对话框显示完整路径
            const fullPath = plus.io.convertLocalFileSystemURL(fileEntry.fullPath);
            uni.showModal({
              title: 'File Saved',
              content: `File saved at: ${fullPath}`,
              showCancel: false
            });
          };
          writer.onerror = (e) => {
            this.showError(e);
          };
  
          // 将内容写入文件
          writer.write(content);
        });
      });
    }, (err) => {
      this.showError(err);
    });
},

    shareLink() {
      if (this.coordinates.length === 0) {
        uni.showToast({
          title: 'No data to share',
          icon: 'none'
        });
        return;
      }

      // 将数据发送到后端，后端返回分享链接
      uni.request({
        url: `${API_BASE_URL}/api/share`,
        method: 'POST',
        data: {
          coordinates: this.coordinates
        },
        success: (res) => {
          const shareLink =API_BASE_URL + res.data.link; // 假设后端返回的链接字段为link
          
          // 将链接复制到剪贴板
          uni.setClipboardData({
            data: shareLink,
            success: () => {
              uni.showModal({
                title: 'Share Link',
                content: `Your share link has been copied to clipboard: ${shareLink}`,
                showCancel: false
              });
            },
            fail: (err) => {
              this.showError(err);
            }
          });
        },
        fail: (err) => {
          this.showError(err);
        }
      });
    },
    showError(error) {
      const errorMessage = error.message || 'Unknown error';
      const errorStack = error.stack || 'No stack trace available';
      uni.showModal({
        title: 'Error',
        content: `An error occurred: ${errorMessage}\nStack Trace: ${errorStack}`,
        showCancel: false
      });
    }
  }
};
</script>





<style>
	/* 保持样式代码不变 */
	.container {
		padding: 20px;
		background-color: #fff;
		display: flex;
		flex-direction: column;
		min-height: 100vh;
	}

	.header {
		position: relative;
		border: 1px solid #ccc;
		border-radius: 10px;
		padding: 10px;
		margin-bottom: 20px;
		height: 150px;
	}

	.cube-image {
		position: absolute;
		width: 30px;
		height: 30px;
	}

	.top-left {
		top: 10px;
		left: 10px;
	}

	.large-cube.bottom-left {
		width: 50px;
		height: 50px;
		bottom: 10px;
		left: 10px;
	}

	.bottom-right {
		bottom: 10px;
		right: 10px;
	}

	.title-section {
		display: flex;
		justify-content: center;
		align-items: center;
		height: 100%;
	}

	.title {
		font-size: 24px;
		font-weight: bold;
		text-align: center;
	}

	.instruction {
		position: absolute;
		top: 10px;
		right: 10px;
		background-color: #f0f0f0;
		border: 1px solid #ccc;
		padding: 3px 6px;
		border-radius: 5px;
		font-size: 10px;
	}

	.section {
		margin-bottom: 20px;
	}

	.section-title {
		font-size: 20px;
		font-weight: bold;
		margin-bottom: 10px;
	}

	.action-button {
		background-color: #f0f0f0;
		border: 1px solid #ccc;
		padding: 10px;
		margin-bottom: 10px;
		border-radius: 5px;
		width: 100%;
		text-align: center;
		font-size: 16px;
		transition: background-color 0.2s;
	}

	.action-button:active {
		background-color: #dcdcdc;
	}

	.footer {
		margin-top: auto;
		text-align: center;
		font-size: 12px;
		color: #666;
		padding: 10px;
	}

	.declaration-title {
		font-weight: bold;
		margin-bottom: 10px;
	}

	.declaration-content,
	.contact,
	.version {
		margin-bottom: 5px;
		display: block;
	}
</style>