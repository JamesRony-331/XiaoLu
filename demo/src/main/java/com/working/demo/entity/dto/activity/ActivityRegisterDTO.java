package com.working.demo.entity.dto.activity;

import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import lombok.Data;

import java.math.BigDecimal;

@Data
public class ActivityRegisterDTO {

    @NotBlank(message = "活动ID不能为空")
    @Size(max = 64, message = "活动ID不能超过64个字符")
    private String activityId;

    @NotBlank(message = "活动标题不能为空")
    @Size(max = 100, message = "活动标题不能超过100个字符")
    private String activityTitle;

    @NotBlank(message = "报名人姓名不能为空")
    @Size(max = 30, message = "报名人姓名不能超过30个字符")
    private String attendeeName;

    @NotBlank(message = "报名人手机号不能为空")
    @Pattern(regexp = "^1[3-9]\\d{9}$", message = "报名人手机号格式不正确")
    private String attendeePhone;

    @NotBlank(message = "支付方式不能为空")
    @Size(max = 30, message = "支付方式不能超过30个字符")
    private String paymentMethod;

    @NotNull(message = "报名金额不能为空")
    @DecimalMin(value = "0.00", message = "报名金额不能小于0")
    private BigDecimal amount;

    @Size(max = 200, message = "备注不能超过200个字符")
    private String remark;
}
