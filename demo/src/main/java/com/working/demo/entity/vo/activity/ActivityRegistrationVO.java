package com.working.demo.entity.vo.activity;

import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
public class ActivityRegistrationVO {

    private Integer id;

    private Integer userId;

    private String activityId;

    private String activityTitle;

    private String attendeeName;

    private String attendeePhone;

    private String paymentMethod;

    private BigDecimal amount;

    private String remark;

    private Integer status;

    private String statusName;

    private LocalDateTime createTime;

    private LocalDateTime updateTime;

    private LocalDateTime cancelTime;

    private String activityDateText;

    private String activityAddress;
}
