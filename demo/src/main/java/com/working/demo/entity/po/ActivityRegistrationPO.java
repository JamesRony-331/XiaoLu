package com.working.demo.entity.po;

import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
public class ActivityRegistrationPO {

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

    private LocalDateTime createTime;

    private LocalDateTime updateTime;

    private LocalDateTime cancelTime;

    private LocalDateTime activityStartTime;

    private LocalDateTime activityEndTime;

    private String activityAddress;
}
