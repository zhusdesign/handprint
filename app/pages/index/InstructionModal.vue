<template>
  <view class="modal-overlay" @click="close">
    <view class="modal-content" @click.stop>
      <text class="modal-title">Software Instructions</text>
      <scroll-view class="modal-body">
        <view style="text-align:left;">
          <text class="modal-section-title">Software Features:</text>
          <text class="modal-paragraph">
            The software is designed to assist designers in capturing the user's movement trajectory and output it as a point cloud set.
          </text>
          
          <text class="modal-section-title">Software Instructions:</text>
          <text class="modal-paragraph">1. Click ‘Start Record’, the software will begin to record the location of the mobile phone.</text>
          <text class="modal-paragraph">2. Click ‘Stop Record’, the software stops recording.</text>
          <text class="modal-paragraph">3. Click ‘Upload Data’, the software will upload the data to the cloud and sort the data.</text>
          <text class="modal-paragraph">4. Click ‘Download File’ or ‘Get Download Link’ to download the file.</text>
          
          <text class="modal-section-title">Frequently Asked Questions:</text>
          <text class="modal-paragraph"><strong>Q:</strong> What should I do if the software cannot capture the movement track?</text>
          <text class="modal-paragraph"><strong>A:</strong> Please check whether you have turned on the positioning authority of the software.</text>
          <text class="modal-paragraph"><strong>Q:</strong> What should I do if the software is not accurate?</text>
          <text class="modal-paragraph"><strong>A:</strong> Calibrate the built-in gyroscope of the mobile phone.</text>
        </view>
      </scroll-view>
      <button class="modal-close-button" @click="close">Close</button>
    </view>
  </view>
</template>

<script>
export default {
  methods: {
    close() {
      this.$emit('close');
    }
  }
}
</script>

<style>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  width: 90%;
  max-width: 400px;
  max-height: 80%;
  background-color: #fff;
  border-radius: 10px;
  padding: 20px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.modal-title {
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 10px;
  text-align: center;
}

.modal-body {
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 20px;
  overflow-y: auto;
  flex-grow: 1;
}

.modal-section-title {
  font-size: 16px;
  font-weight: bold;
  color: #007aff;
  margin-top: 10px;
  margin-bottom: 5px;
  display: block;
}

.modal-paragraph {
  margin-bottom: 10px;
  display: block;
}

.modal-close-button {
  width: 100%;
  padding: 10px;
  background-color: #007aff;
  color: #fff;
  border-radius: 5px;
  text-align: center;
  margin-top: 10px;
  font-size: 16px;
  font-weight: bold; /* 加粗字体 */
  display: flex;
  justify-content: center;
  align-items: center;
  line-height: 1; /* 确保按钮文字行高一致 */
}

</style>
