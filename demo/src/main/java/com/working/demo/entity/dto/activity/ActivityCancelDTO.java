package com.working.demo.entity.dto.activity;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import lombok.Data;

@Data
public class ActivityCancelDTO {

    @NotBlank(message = "活动ID不能为空")
    @Size(max = 64, message = "活动ID不能超过64个字符")
    private String activityId;
}
